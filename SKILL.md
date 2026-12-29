# Claude three.js guide

Use this skill for any three.js work: building a 3D model or scene in code,
loading models, materials, lighting, animation, controls, post-processing,
WebGPU and TSL, or fixing a scene that renders wrong. It also applies when
the user just says "bikin model 3D" or "three.js" without naming a class.

## The reference

`references/threejs-docs.md` holds the full official documentation, all 819
pages from https://threejs.org/docs/ in sidebar order (Core, Addons, TSL,
Global). `references/index.md` lists every page with a one-line description,
grouped by section.

Look things up instead of recalling them. API details drift between releases
and memory fills gaps with plausible inventions. To read one class:

```bash
grep -n '^# PerspectiveCamera$' references/threejs-docs.md
```

Then read from that line to the next `---` separator. When you do not know
which class you need, search the index first, then read the page. TSL and
Global are single large pages with hundreds of anchored entries, so grep
inside them for the function name.

Check the constructor signature, defaults, and property names on the page
before writing code that uses them. If the docs and your memory disagree,
the docs win.

The copy is kept current, not frozen. `scripts/update-docs.py`
re-downloads every page from threejs.org and rebuilds both reference
files, writing only when upstream changed. It runs on an hourly check
in Bowo's setup. Run it by hand when the copy looks stale.

## Why models come out wrong

Code that runs is not code that looks right. A floating arm throws no error,
and three.js has no notion of parts being attached. Parenting shares a
transform; it does not make surfaces touch. Positions, rotations, and pivots
are written blind, and an error at the shoulder moves the elbow, the hand,
and whatever the hand holds.

So the workflow below separates deciding sizes from writing geometry, and it
ends with looking at renders. Skipping the look is how bad models ship.

## Building a model

### 1. Write the spec first

Before any geometry, list the parts with their parent, their size as a
fraction of total height H, and the shape each one takes. Mark each number
as measured from a reference, known from a ratio table, or assumed. When
there is no reference image, start from known proportions and adjust for
style on purpose: a realistic adult head is about 0.13H, shoulder width
0.25H, hip joint 0.53H; a cartoon figure runs 4 to 5 heads tall, chibi 2
to 3.

### 2. Block out in grey

Build the whole model from simple shapes in one grey material, in a neutral
pose. Join parts through named sockets at the joints rather than hand-typed
world positions, and sink each part slightly into its parent so surfaces
actually meet. Keep one axis convention the whole way through: Y up, facing
+Z, base at y=0, H=1. Put dimensions in the geometry, never by scaling a
group, because scaled groups distort children in ways that surface later.

Render the blockout from the front, side, and three-quarter view and look at
the images. Fix proportions at this stage. Detail added over wrong
proportions has to be redone.

### 3. Refine one part at a time

Replace each blockout shape with its real geometry, checking the render after
each part. Reach for lathe, tube, extrude, and custom buffer geometry before
settling for boxes and spheres; bare primitives are what make a model look
stiff. Use them where the real object has that shape.

### 4. Pose, then materials

Pose by rotating sockets only. Materials come last, from a small palette of
PBR materials with an environment map and fixed lighting. Materials should
never be used to hide a geometry fault.

## Verifying

Render orthographic views (front, back, left, right, top, three-quarter)
into one sheet and open it. Check three things against the spec: each part's
size, whether every part touches its parent, and the silhouette against the
reference. Numbers beat impressions here; a gap measured in the scene graph
is a fact, "looks attached" is a guess.

Fix one root cause per round and say what numeric change you expect before
rerunning. If a round makes another check worse, revert it. When three or
more parts fail together, the spec or a parent transform is wrong, so go
back to the blockout instead of patching parts. When a part's base shape is
wrong, rebuild that part rather than nudging it.

Some things code-built geometry does badly: realistic faces, hands, hair,
cloth, animals. Load a GLB for those parts and keep the socket, checking its
scale and facing after import.

Never say a model is done, complete, or fixed unless the renders were
produced after the last edit and you opened them. Report what you saw in
each view and name the defects that remain. If checks fail, say so plainly
with the failures listed.

## Scene setup defaults

- Import three.js as an ES module with an import map, and pin the version.
  Addons live under `three/addons/`.
- Set `renderer.outputColorSpace` and use ACES tone mapping unless the
  project already chose otherwise.
- Handle resize, cap pixel ratio at 2, and dispose geometries, materials,
  and textures when a scene is torn down.
- For animation, drive everything from one clock in the render loop.
  `AnimationMixer` handles clips; update it with the frame delta.
- Shadows cost performance. Enable them per light and per mesh, and keep the
  shadow camera tight around the subject.

## Common traps

- Forgetting `geometry.computeVertexNormals()` after editing positions by
  hand, which leaves lighting flat or wrong.
- Updating a `BufferAttribute` without setting `needsUpdate`, so the GPU
  keeps the old data.
- Mixing color spaces on textures. Color maps are sRGB; data maps such as
  roughness and normal maps are linear.
- Rotating a mesh around its center when the pivot should be at a joint.
  Wrap it in a group positioned at the joint and offset the mesh inside.
- Assuming a loader's result is centered or scaled to the scene. Measure
  the bounding box after load and normalize from that.
