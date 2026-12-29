# claude-three-js-guide

A three.js guide for AI coding agents. It pairs a working method for
building 3D models in code with a complete copy of the official three.js
documentation, so the agent reads the real API instead of recalling it.

## Why

Code that runs is not code that looks right. A floating arm throws no
error, and three.js has no notion of parts being attached, so models
built blind come out with wrong proportions, disconnected parts, and a
stiff primitive look. This skill separates deciding sizes from writing
geometry, joins parts through named sockets, and ends every round by
looking at renders before anything is called done.

## What is inside

- `SKILL.md` — the guide itself: spec first, grey blockout, refine one
  part at a time, pose, then materials, with render verification and
  the common traps.
- `references/threejs-docs.md` — the full official documentation from
  [threejs.org/docs](https://threejs.org/docs/), all 819 pages in
  sidebar order (Core, Addons, TSL, Global), one Markdown file you can
  grep.
- `references/index.md` — every page grouped by section with a one-line
  description.
- `scripts/update-docs.py` — refreshes the documentation copy. It
  downloads every page the official sidebar links to, rebuilds both
  reference files, and writes only when the content actually changed.
- `evals/evals.json` — sample prompts for testing the skill.

## Keeping the docs current

The bundled copy is not frozen. `scripts/update-docs.py` re-downloads
the documentation from threejs.org and rebuilds the references, so the
copy tracks upstream instead of going stale:

```bash
python3 scripts/update-docs.py          # refresh if upstream changed
python3 scripts/update-docs.py --check  # report only, exit 10 if stale
```

In the author's setup this runs on an hourly check: when the official
docs change, the copy and index are rebuilt and pushed here.

## Using it

Point your agent at `SKILL.md` for any three.js work: building a model
or scene, loading GLB files, materials and lighting, animation,
controls, post-processing, WebGPU and TSL, or fixing a scene that
renders wrong. For API details, grep the bundled docs instead of
guessing:

```bash
grep -n '^# PerspectiveCamera$' references/threejs-docs.md
```

## License

The guide and scripts are MIT. The bundled documentation in
`references/` is the three.js documentation, copyright the three.js
authors, also MIT. See `LICENSE`.
