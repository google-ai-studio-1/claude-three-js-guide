# three.js documentation index

Every page in `threejs-docs.md`, grouped the way the official sidebar groups it.
Search the full text with `grep -n '^# ClassName$' references/threejs-docs.md`,
then read from that line to the next `---` separator.

## Core / Animation (14)

- **AnimationAction** — An instance of AnimationAction schedules the playback of an animation which is stored in
- **AnimationClip** — A reusable set of keyframe tracks which represent an animation.
- **AnimationMixer** — AnimationMixer is a player for animations on a particular object in the scene. When multiple
- **AnimationObjectGroup** — A group of objects that receives a shared animation state.
- **AnimationUtils** — A class with various methods to assist with animations.
- **BooleanKeyframeTrack** — KeyframeTrack →
- **ColorKeyframeTrack** — KeyframeTrack →
- **KeyframeTrack** — Represents a timed sequence of keyframes, which are composed of lists of times and related values,
- **NumberKeyframeTrack** — KeyframeTrack →
- **PropertyBinding** — This holds a reference to a real property in the scene graph; used internally.
- **PropertyMixer** — Buffered scene graph property that allows weighted accumulation; used internally.
- **QuaternionKeyframeTrack** — KeyframeTrack →
- **StringKeyframeTrack** — KeyframeTrack →
- **VectorKeyframeTrack** — KeyframeTrack →

## Core / Audio (5)

- **Audio** — EventDispatcher → Object3D →
- **AudioAnalyser** — This class can be used to analyse audio data.
- **AudioContext** — Manages the global audio context in the engine.
- **AudioListener** — EventDispatcher → Object3D →
- **PositionalAudio** — EventDispatcher → Object3D → Audio →

## Core / Cameras (6)

- **ArrayCamera** — EventDispatcher → Object3D → Camera → PerspectiveCamera →
- **Camera** — EventDispatcher → Object3D →
- **CubeCamera** — EventDispatcher → Object3D →
- **OrthographicCamera** — EventDispatcher → Object3D → Camera →
- **PerspectiveCamera** — EventDispatcher → Object3D → Camera →
- **StereoCamera** — A special type of camera that uses two perspective cameras with stereoscopic projection. Can be

## Core / Core (27)

- **BufferAttribute** — This class stores data for an attribute (such as vertex positions, face indices, normals, colors,
- **BufferGeometry** — EventDispatcher →
- **Clock** — Class for keeping track of time.
- **EventDispatcher** — This modules allows to dispatch event objects on custom JavaScript objects.
- **Float16BufferAttribute** — BufferAttribute →
- **Float32BufferAttribute** — BufferAttribute →
- **GLBufferAttribute** — An alternative version of a buffer attribute with more control over the VBO.
- **InstancedBufferAttribute** — BufferAttribute →
- **InstancedBufferGeometry** — An instanced version of a geometry.
- **InstancedInterleavedBuffer** — InterleavedBuffer →
- **Int16BufferAttribute** — BufferAttribute →
- **Int32BufferAttribute** — BufferAttribute →
- **Int8BufferAttribute** — BufferAttribute →
- **InterleavedBuffer** — "Interleaved" means that multiple attributes, possibly of different types, (e.g., position, normal,
- **InterleavedBufferAttribute** — An alternative version of a buffer attribute with interleaved data. Interleaved attributes share a
- **Layers** — A layers object assigns an 3D object to 1 or more of 32 layers numbered 0 to 31 - internally the
- **Object3D** — EventDispatcher →
- **Raycaster** — This class is designed to assist with raycasting. Raycasting is used for mouse picking (working out
- **RenderTarget** — EventDispatcher →
- **RenderTarget3D** — EventDispatcher → RenderTarget →
- **Timer** — This class is an alternative to Clock with a different API design and behavior. The goal is to
- **Uint16BufferAttribute** — BufferAttribute →
- **Uint32BufferAttribute** — BufferAttribute →
- **Uint8BufferAttribute** — BufferAttribute →
- **Uint8ClampedBufferAttribute** — BufferAttribute →
- **Uniform** — Represents a uniform which is a global shader variable. They are passed to shader programs.
- **UniformsGroup** — EventDispatcher →

## Core / Extras (23)

- **ArcCurve** — Curve → EllipseCurve →
- **CatmullRomCurve3** — Curve →
- **Controls** — EventDispatcher →
- **CubicBezierCurve** — Curve →
- **CubicBezierCurve3** — Curve →
- **Curve** — An abstract base class for creating an analytic curve object that contains methods for
- **CurvePath** — Curve →
- **DataUtils** — A class containing utility functions for data.
- **Earcut** — An implementation of the earcut polygon triangulation algorithm. The code is a port of
- **EllipseCurve** — Curve →
- **ImageUtils** — A class containing utility functions for images.
- **LineCurve** — Curve →
- **LineCurve3** — Curve →
- **PMREMGenerator** — Generates a Prefiltered, Mipmapped Radiance Environment Map (PMREM) for image-based lighting. The
- **Path** — Curve → CurvePath →
- **QuadraticBezierCurve** — Curve →
- **QuadraticBezierCurve3** — Curve →
- **Shape** — Curve → CurvePath → Path →
- **ShapePath** — This class is used to convert a series of paths to an array of shapes. It is specifically used in
- **ShapeUtils** — A class containing utility functions for shapes.
- **SplineCurve** — Curve →
- **TextureUtils** — A class containing utility functions for textures.
- **Interpolations** — Interpolations contains spline and Bézier functions internally used by concrete curve classes.

## Core / Geometries (21)

- **BoxGeometry** — EventDispatcher → BufferGeometry →
- **CapsuleGeometry** — EventDispatcher → BufferGeometry →
- **CircleGeometry** — EventDispatcher → BufferGeometry →
- **ConeGeometry** — EventDispatcher → BufferGeometry → CylinderGeometry →
- **CylinderGeometry** — EventDispatcher → BufferGeometry →
- **DodecahedronGeometry** — EventDispatcher → BufferGeometry → PolyhedronGeometry →
- **EdgesGeometry** — EventDispatcher → BufferGeometry →
- **ExtrudeGeometry** — EventDispatcher → BufferGeometry →
- **IcosahedronGeometry** — EventDispatcher → BufferGeometry → PolyhedronGeometry →
- **LatheGeometry** — EventDispatcher → BufferGeometry →
- **OctahedronGeometry** — EventDispatcher → BufferGeometry → PolyhedronGeometry →
- **PlaneGeometry** — EventDispatcher → BufferGeometry →
- **PolyhedronGeometry** — EventDispatcher → BufferGeometry →
- **RingGeometry** — EventDispatcher → BufferGeometry →
- **ShapeGeometry** — EventDispatcher → BufferGeometry →
- **SphereGeometry** — EventDispatcher → BufferGeometry →
- **TetrahedronGeometry** — EventDispatcher → BufferGeometry → PolyhedronGeometry →
- **TorusGeometry** — EventDispatcher → BufferGeometry →
- **TorusKnotGeometry** — EventDispatcher → BufferGeometry →
- **TubeGeometry** — EventDispatcher → BufferGeometry →
- **WireframeGeometry** — EventDispatcher → BufferGeometry →

## Core / Helpers (13)

- **ArrowHelper** — EventDispatcher → Object3D →
- **AxesHelper** — EventDispatcher → Object3D → Line → LineSegments →
- **Box3Helper** — EventDispatcher → Object3D → Line → LineSegments →
- **BoxHelper** — EventDispatcher → Object3D → Line → LineSegments →
- **CameraHelper** — EventDispatcher → Object3D → Line → LineSegments →
- **DirectionalLightHelper** — EventDispatcher → Object3D →
- **GridHelper** — EventDispatcher → Object3D → Line → LineSegments →
- **HemisphereLightHelper** — EventDispatcher → Object3D →
- **PlaneHelper** — EventDispatcher → Object3D → Line →
- **PointLightHelper** — EventDispatcher → Object3D → Mesh →
- **PolarGridHelper** — EventDispatcher → Object3D → Line → LineSegments →
- **SkeletonHelper** — EventDispatcher → Object3D → Line → LineSegments →
- **SpotLightHelper** — EventDispatcher → Object3D →

## Core / Lights (14)

- **AmbientLight** — EventDispatcher → Object3D → Light →
- **DirectionalLight** — EventDispatcher → Object3D → Light →
- **DirectionalLightShadow** — LightShadow →
- **HemisphereLight** — EventDispatcher → Object3D → Light →
- **IESSpotLight** — EventDispatcher → Object3D → Light → SpotLight →
- **Light** — EventDispatcher → Object3D →
- **LightProbe** — EventDispatcher → Object3D → Light →
- **LightShadow** — Abstract base class for light shadow classes. These classes represent the shadow configuration for
- **PointLight** — EventDispatcher → Object3D → Light →
- **PointLightShadow** — LightShadow →
- **ProjectorLight** — EventDispatcher → Object3D → Light → SpotLight →
- **RectAreaLight** — EventDispatcher → Object3D → Light →
- **SpotLight** — EventDispatcher → Object3D → Light →
- **SpotLightShadow** — LightShadow →

## Core / Loaders (19)

- **AnimationLoader** — Loader →
- **AudioLoader** — Loader →
- **BufferGeometryLoader** — Loader →
- **Cache** — A simple caching system, used internally by FileLoader, ImageLoader and ImageBitmapLoader. To
- **CompressedTextureLoader** — Loader →
- **CubeTextureLoader** — Loader →
- **DataTextureLoader** — Loader →
- **FileLoader** — Loader →
- **ImageBitmapLoader** — Loader →
- **ImageLoader** — Loader →
- **Loader** — Abstract base class for loaders.
- **LoaderUtils** — A class with loader utility functions.
- **LoadingManager** — Handles and keeps track of loaded and pending data. A default global instance of this class is
- **MaterialLoader** — Loader →
- **NodeLoader** — Loader →
- **NodeMaterialLoader** — Loader → MaterialLoader →
- **NodeObjectLoader** — Loader → ObjectLoader →
- **ObjectLoader** — Loader →
- **TextureLoader** — Loader →

## Core / Materials (38)

- **Line2NodeMaterial** — EventDispatcher → Material → NodeMaterial →
- **LineBasicMaterial** — EventDispatcher → Material →
- **LineBasicNodeMaterial** — EventDispatcher → Material → NodeMaterial →
- **LineDashedMaterial** — EventDispatcher → Material → LineBasicMaterial →
- **LineDashedNodeMaterial** — EventDispatcher → Material → NodeMaterial →
- **Material** — EventDispatcher →
- **MeshBasicMaterial** — EventDispatcher → Material →
- **MeshBasicNodeMaterial** — EventDispatcher → Material → NodeMaterial →
- **MeshDepthMaterial** — EventDispatcher → Material →
- **MeshDistanceMaterial** — EventDispatcher → Material →
- **MeshLambertMaterial** — EventDispatcher → Material →
- **MeshLambertNodeMaterial** — EventDispatcher → Material → NodeMaterial →
- **MeshMatcapMaterial** — EventDispatcher → Material →
- **MeshMatcapNodeMaterial** — EventDispatcher → Material → NodeMaterial →
- **MeshNormalMaterial** — EventDispatcher → Material →
- **MeshNormalNodeMaterial** — EventDispatcher → Material → NodeMaterial →
- **MeshPhongMaterial** — EventDispatcher → Material →
- **MeshPhongNodeMaterial** — EventDispatcher → Material → NodeMaterial →
- **MeshPhysicalMaterial** — EventDispatcher → Material → MeshStandardMaterial →
- **MeshPhysicalNodeMaterial** — EventDispatcher → Material → NodeMaterial → MeshStandardNodeMaterial →
- **MeshSSSNodeMaterial** — EventDispatcher → Material → NodeMaterial → MeshStandardNodeMaterial → MeshPhysicalNodeMaterial →
- **MeshStandardMaterial** — EventDispatcher → Material →
- **MeshStandardNodeMaterial** — EventDispatcher → Material → NodeMaterial →
- **MeshToonMaterial** — EventDispatcher → Material →
- **MeshToonNodeMaterial** — EventDispatcher → Material → NodeMaterial →
- **NodeMaterial** — EventDispatcher → Material →
- **NodeMaterialInstance** — EventDispatcher → Material →
- **NodeMaterialObserver** — This class is used by WebGPURenderer as management component. It's primary purpose is to determine
- **PointsMaterial** — EventDispatcher → Material →
- **PointsNodeMaterial** — EventDispatcher → Material → NodeMaterial → SpriteNodeMaterial →
- **RawShaderMaterial** — EventDispatcher → Material → ShaderMaterial →
- **SSSLightingModel** — LightingModel → PhysicalLightingModel →
- **ShaderMaterial** — EventDispatcher → Material →
- **ShadowMaterial** — EventDispatcher → Material →
- **ShadowNodeMaterial** — EventDispatcher → Material → NodeMaterial →
- **SpriteMaterial** — EventDispatcher → Material →
- **SpriteNodeMaterial** — EventDispatcher → Material → NodeMaterial →
- **VolumeNodeMaterial** — EventDispatcher → Material → NodeMaterial →

## Core / Math (28)

- **BezierInterpolant** — Interpolant →
- **Box2** — Represents an axis-aligned bounding box (AABB) in 2D space.
- **Box3** — Represents an axis-aligned bounding box (AABB) in 3D space.
- **Color** — A Color instance is represented by RGB components in the linear *working color space*, which
- **CubicInterpolant** — Interpolant →
- **Cylindrical** — This class can be used to represent points in 3D space as Cylindrical coordinates.
- **DiscreteInterpolant** — Interpolant →
- **Euler** — A class representing Euler angles.
- **Frustum** — Frustums are used to determine what is inside the camera's field of view. They help speed up the
- **FrustumArray** — FrustumArray is used to determine if an object is visible in at least one camera from an array of
- **Interpolant** — Abstract base class of interpolants over parametric samples.
- **Line3** — An analytical line segment in 3D space represented by a start and end point.
- **LinearInterpolant** — Interpolant →
- **MathUtils** — A collection of math utility functions.
- **Matrix2** — Represents a 2x2 matrix.
- **Matrix3** — Represents a 3x3 matrix.
- **Matrix4** — Represents a 4x4 matrix.
- **Plane** — A two dimensional surface that extends infinitely in 3D space, represented in Hessian normal form
- **Quaternion** — Class for representing a Quaternion. Quaternions are used in three.js to represent rotations.
- **QuaternionLinearInterpolant** — Interpolant →
- **Ray** — A ray that emits from an origin in a certain direction. The class is used by Raycaster to assist
- **Sphere** — An analytical 3D sphere defined by a center and radius. This class is mainly used as a Bounding
- **Spherical** — This class can be used to represent points in 3D space as Spherical coordinates.
- **SphericalHarmonics3** — Represents a third-order spherical harmonics (SH). Light probes use this class to encode lighting
- **Triangle** — A geometric triangle as defined by three vectors representing its three corners.
- **Vector2** — Class representing a 2D vector. A 2D vector is an ordered pair of numbers (labeled x and y), which
- **Vector3** — Class representing a 3D vector. A 3D vector is an ordered triplet of numbers (labeled x, y and z),
- **Vector4** — Class representing a 4D vector. A 4D vector is an ordered quadruplet of numbers (labeled x, y, z

## Core / Nodes (144)

- **AONode** — EventDispatcher → Node → LightingNode →
- **AmbientLightNode** — EventDispatcher → Node → LightingNode → AnalyticLightNode →
- **AnalyticLightNode** — EventDispatcher → Node → LightingNode →
- **ArrayElementNode** — EventDispatcher → Node →
- **ArrayNode** — EventDispatcher → Node →
- **AssignNode** — EventDispatcher → Node →
- **AtomicFunctionNode** — EventDispatcher → Node →
- **AttributeNode** — EventDispatcher → Node →
- **BarrierNode** — EventDispatcher → Node →
- **BasicEnvironmentNode** — EventDispatcher → Node → LightingNode →
- **BasicLightMapNode** — EventDispatcher → Node → LightingNode →
- **BasicLightingModel** — LightingModel →
- **BitcastNode** — EventDispatcher → Node →
- **BitcountNode** — EventDispatcher → Node → MathNode →
- **BufferAttributeNode** — EventDispatcher → Node → InputNode →
- **BufferNode** — EventDispatcher → Node → InputNode → UniformNode →
- **BuiltinNode** — EventDispatcher → Node →
- **BumpMapNode** — EventDispatcher → Node →
- **BypassNode** — EventDispatcher → Node →
- **ClippingNode** — EventDispatcher → Node →
- **CodeNode** — EventDispatcher → Node →
- **ColorSpaceNode** — EventDispatcher → Node →
- **ComputeBuiltinNode** — EventDispatcher → Node →
- **ComputeNode** — EventDispatcher → Node →
- **ConditionalNode** — EventDispatcher → Node →
- **ConstNode** — EventDispatcher → Node → InputNode →
- **ContextNode** — EventDispatcher → Node →
- **ConvertNode** — EventDispatcher → Node →
- **CubeMapNode** — EventDispatcher → Node →
- **CubeTextureNode** — EventDispatcher → Node → InputNode → UniformNode → TextureNode →
- **DeferredNode** — EventDispatcher → Node →
- **DirectionalLightNode** — EventDispatcher → Node → LightingNode → AnalyticLightNode →
- **EnvironmentNode** — EventDispatcher → Node → LightingNode →
- **EventNode** — EventDispatcher → Node →
- **ExpressionNode** — EventDispatcher → Node →
- **FlipNode** — EventDispatcher → Node →
- **FrontFacingNode** — EventDispatcher → Node →
- **FunctionCallNode** — EventDispatcher → Node →
- **FunctionNode** — EventDispatcher → Node → CodeNode →
- **FunctionOverloadingNode** — EventDispatcher → Node →
- **GLSLNodeFunction** — NodeFunction →
- **GLSLNodeParser** — NodeParser →
- **HemisphereLightNode** — EventDispatcher → Node → LightingNode → AnalyticLightNode →
- **IESSpotLightNode** — EventDispatcher → Node → LightingNode → AnalyticLightNode → SpotLightNode →
- **IndexNode** — EventDispatcher → Node →
- **InputNode** — EventDispatcher → Node →
- **InspectorNode** — EventDispatcher → Node →
- **IrradianceNode** — EventDispatcher → Node → LightingNode →
- **IsolateNode** — EventDispatcher → Node →
- **JoinNode** — EventDispatcher → Node →
- **LightProbeNode** — EventDispatcher → Node → LightingNode → AnalyticLightNode →
- **LightingContextNode** — EventDispatcher → Node → ContextNode →
- **LightingModel** — Abstract class for implementing lighting models. The module defines multiple methods that concrete
- **LightingNode** — EventDispatcher → Node →
- **LightsNode** — EventDispatcher → Node →
- **LoopNode** — EventDispatcher → Node →
- **MRTNode** — EventDispatcher → Node → OutputStructNode →
- **MaterialNode** — EventDispatcher → Node →
- **MaterialReferenceNode** — EventDispatcher → Node → ReferenceNode →
- **MathNode** — EventDispatcher → Node →
- **MaxMipLevelNode** — EventDispatcher → Node → InputNode → UniformNode →
- **MemberNode** — EventDispatcher → Node →
- **ModelNode** — EventDispatcher → Node → Object3DNode →
- **Node** — EventDispatcher →
- **NodeAttribute** — NodeBuilder is going to create instances of this class during the build process of nodes. They
- **NodeBuilder** — Base class for builders which generate a shader program based on a 3D object and its node material
- **NodeCache** — This utility class is used in NodeBuilder as an internal cache data structure for node data.
- **NodeCode** — NodeBuilder is going to create instances of this class during the build process of nodes. They
- **NodeError** — Custom error class for node-related errors, including stack trace information.
- **NodeFrame** — Management class for updating nodes. The module tracks metrics like the elapsed time, delta time,
- **NodeFunction** — Base class for node functions. A derived module must be implemented for each supported native
- **NodeFunctionInput** — Describes the input of a NodeFunction.
- **NodeParser** — Base class for node parsers. A derived parser must be implemented for each supported native shader
- **NodeUniform** — NodeBuilder is going to create instances of this class during the build process of nodes. They
- **NodeVar** — NodeBuilder is going to create instances of this class during the build process of nodes. They
- **NodeVarying** — NodeVar →
- **NormalMapNode** — EventDispatcher → Node →
- **Object3DNode** — EventDispatcher → Node →
- **OperatorNode** — EventDispatcher → Node →
- **OutputStructNode** — EventDispatcher → Node →
- **OverrideContextNode** — EventDispatcher → Node → ContextNode →
- **PMREMNode** — EventDispatcher → Node →
- **PackFloatNode** — EventDispatcher → Node →
- **Packed4x8IntegerNode** — EventDispatcher → Node →
- **ParameterNode** — EventDispatcher → Node → PropertyNode →
- **PassMultipleTextureNode** — EventDispatcher → Node → InputNode → UniformNode → TextureNode → PassTextureNode →
- **PassNode** — EventDispatcher → Node →
- **PassTextureNode** — EventDispatcher → Node → InputNode → UniformNode → TextureNode →
- **PhongLightingModel** — LightingModel → BasicLightingModel →
- **PhysicalLightingModel** — LightingModel →
- **PointLightNode** — EventDispatcher → Node → LightingNode → AnalyticLightNode →
- **PointShadowNode** — EventDispatcher → Node → ShadowBaseNode → ShadowNode →
- **PointUVNode** — EventDispatcher → Node →
- **ProjectorLightNode** — EventDispatcher → Node → LightingNode → AnalyticLightNode → SpotLightNode →
- **PropertyNode** — EventDispatcher → Node →
- **RTTNode** — EventDispatcher → Node → InputNode → UniformNode → TextureNode →
- **RangeNode** — EventDispatcher → Node →
- **RectAreaLightNode** — EventDispatcher → Node → LightingNode → AnalyticLightNode →
- **ReferenceAttributeNode** — EventDispatcher → Node →
- **ReferenceBaseNode** — EventDispatcher → Node →
- **ReferenceNode** — EventDispatcher → Node →
- **ReflectorNode** — EventDispatcher → Node → InputNode → UniformNode → TextureNode →
- **RenderOutputNode** — EventDispatcher → Node →
- **RendererReferenceNode** — EventDispatcher → Node → ReferenceBaseNode →
- **RotateNode** — EventDispatcher → Node →
- **SampleNode** — EventDispatcher → Node →
- **SetNode** — EventDispatcher → Node →
- **ShadowBaseNode** — EventDispatcher → Node →
- **ShadowMaskModel** — LightingModel →
- **ShadowNode** — EventDispatcher → Node → ShadowBaseNode →
- **SplitNode** — EventDispatcher → Node →
- **SpotLightNode** — EventDispatcher → Node → LightingNode → AnalyticLightNode →
- **StackNode** — EventDispatcher → Node →
- **StackTrace** — Class representing a stack trace for debugging purposes.
- **StorageBufferNode** — EventDispatcher → Node → InputNode → UniformNode → BufferNode →
- **StorageStructNode** — EventDispatcher → Node → InputNode → UniformNode → BufferNode → StorageBufferNode →
- **StorageTexture3DNode** — EventDispatcher → Node → InputNode → UniformNode → TextureNode → StorageTextureNode →
- **StorageTextureNode** — EventDispatcher → Node → InputNode → UniformNode → TextureNode →
- **StructNode** — EventDispatcher → Node →
- **StructTypeNode** — EventDispatcher → Node →
- **SubBuildNode** — EventDispatcher → Node →
- **SubgroupFunctionNode** — EventDispatcher → Node →
- **TempNode** — EventDispatcher → Node →
- **Texture3DNode** — EventDispatcher → Node → InputNode → UniformNode → TextureNode →
- **TextureNode** — EventDispatcher → Node → InputNode → UniformNode →
- **TextureSizeNode** — EventDispatcher → Node →
- **ToneMappingNode** — EventDispatcher → Node →
- **ToonLightingModel** — LightingModel →
- **ToonOutlinePassNode** — EventDispatcher → Node → PassNode →
- **UniformArrayNode** — EventDispatcher → Node → InputNode → UniformNode → BufferNode →
- **UniformGroupNode** — EventDispatcher → Node →
- **UniformNode** — EventDispatcher → Node → InputNode →
- **UnpackFloatNode** — EventDispatcher → Node →
- **UserDataNode** — EventDispatcher → Node → ReferenceNode →
- **VarNode** — EventDispatcher → Node →
- **VaryingNode** — EventDispatcher → Node →
- **VelocityNode** — EventDispatcher → Node →
- **VertexColorNode** — EventDispatcher → Node → AttributeNode →
- **ViewportDepthNode** — EventDispatcher → Node →
- **ViewportDepthTextureNode** — EventDispatcher → Node → InputNode → UniformNode → TextureNode → ViewportTextureNode →
- **ViewportSharedTextureNode** — EventDispatcher → Node → InputNode → UniformNode → TextureNode → ViewportTextureNode →
- **ViewportTextureNode** — EventDispatcher → Node → InputNode → UniformNode → TextureNode →
- **VolumetricLightingModel** — LightingModel →
- **WorkgroupInfoNode** — EventDispatcher → Node →

## Core / Objects (14)

- **BatchedMesh** — EventDispatcher → Object3D → Mesh →
- **Bone** — EventDispatcher → Object3D →
- **ClippingGroup** — EventDispatcher → Object3D → Group →
- **Group** — EventDispatcher → Object3D →
- **InstancedMesh** — EventDispatcher → Object3D → Mesh →
- **LOD** — EventDispatcher → Object3D →
- **Line** — EventDispatcher → Object3D →
- **LineLoop** — EventDispatcher → Object3D → Line →
- **LineSegments** — EventDispatcher → Object3D → Line →
- **Mesh** — EventDispatcher → Object3D →
- **Points** — EventDispatcher → Object3D →
- **Skeleton** — Class for representing the armatures in three.js. The skeleton is defined by a hierarchy of bones.
- **SkinnedMesh** — EventDispatcher → Object3D → Mesh →
- **Sprite** — EventDispatcher → Object3D →

## Core / Renderers (39)

- **Backend** — Most of the rendering related logic is implemented in the Renderer module and related management
- **BlendMode** — Represents blending configuration.
- **BundleGroup** — EventDispatcher → Object3D → Group →
- **CanvasTarget** — EventDispatcher →
- **CubeRenderTarget** — EventDispatcher → RenderTarget →
- **DirectRenderPipeline** — RenderPipeline →
- **GLSLNodeBuilder** — NodeBuilder →
- **GPUTimer** — Measures the GPU time of the render and compute passes issued between GPUTimer#begin and
- **IndirectStorageBufferAttribute** — BufferAttribute → StorageBufferAttribute →
- **Info** — This renderer module provides a series of statistical information about the GPU memory and the
- **InspectorBase** — EventDispatcher →
- **PostProcessing** — Constructs a new post processing management module.
- **QuadMesh** — EventDispatcher → Object3D → Mesh →
- **ReadbackBuffer** — EventDispatcher →
- **RenderPipeline** — This module is responsible to manage the rendering pipeline setups in apps. You usually create a
- **Renderer** — Base class for renderers.
- **StandardDrawingPipeline** — Decides which objects of a scene are rendered and how they are submitted to the render list. The
- **StandardNodeLibrary** — NodeLibrary →
- **Storage3DTexture** — EventDispatcher → Texture →
- **StorageArrayTexture** — EventDispatcher → Texture →
- **StorageBufferAttribute** — BufferAttribute →
- **StorageInstancedBufferAttribute** — BufferAttribute → InstancedBufferAttribute →
- **StorageTexture** — EventDispatcher → Texture →
- **TimestampQueryPool** — Abstract base class of a timestamp query pool. While GPU timers are active, the backend allocates
- **WGSLNodeBuilder** — NodeBuilder →
- **WGSLNodeFunction** — NodeFunction →
- **WGSLNodeParser** — NodeParser →
- **WebGL3DRenderTarget** — EventDispatcher → RenderTarget → WebGLRenderTarget →
- **WebGLArrayRenderTarget** — EventDispatcher → RenderTarget → WebGLRenderTarget →
- **WebGLCubeRenderTarget** — EventDispatcher → RenderTarget → WebGLRenderTarget →
- **WebGLRenderTarget** — EventDispatcher → RenderTarget →
- **WebGLRenderer** — This renderer uses WebGL 2 to display scenes.
- **WebGLTimestampQueryPool** — TimestampQueryPool →
- **WebGPURenderer** — Renderer →
- **WebGPUTimestampQueryPool** — TimestampQueryPool →
- **WebXRDepthSensing** — A XR module that manages the access to the Depth Sensing API.
- **WebXRManager** — EventDispatcher →
- **XRManager** — EventDispatcher →
- **UniformsUtils** — Provides utility functions for managing uniforms.

## Core / Scenes (3)

- **Fog** — This class can be used to define a range fog that smoothly grows denser from no fog at near to full
- **FogExp2** — This class can be used to define an exponential squared fog, which gives a clear view near the
- **Scene** — EventDispatcher → Object3D →

## Core / Textures (18)

- **CanvasTexture** — EventDispatcher → Texture →
- **CompressedArrayTexture** — EventDispatcher → Texture → CompressedTexture →
- **CompressedCubeTexture** — EventDispatcher → Texture → CompressedTexture →
- **CompressedTexture** — EventDispatcher → Texture →
- **CubeDepthTexture** — EventDispatcher → Texture → DepthTexture →
- **CubeTexture** — EventDispatcher → Texture →
- **Data3DTexture** — EventDispatcher → Texture →
- **DataArrayTexture** — EventDispatcher → Texture →
- **DataTexture** — EventDispatcher → Texture →
- **DepthTexture** — EventDispatcher → Texture →
- **ExternalTexture** — EventDispatcher → Texture →
- **FramebufferTexture** — EventDispatcher → Texture →
- **HTMLTexture** — EventDispatcher → Texture →
- **Source** — Constructs a new texture source.
- **Texture** — EventDispatcher →
- **TextureSource** — Represents the data source of a texture.
- **VideoFrameTexture** — EventDispatcher → Texture → VideoTexture →
- **VideoTexture** — EventDispatcher → Texture →

## Addons / Animation (3)

- **AnimationClipCreator** — A utility class with factory methods for creating basic animation clips.
- **CCDIKHelper** — EventDispatcher → Object3D →
- **CCDIKSolver** — This class solves the Inverse Kinematics Problem with a CCD Algorithm.

## Addons / Capabilities (2)

- **WebGL** — A utility module with basic WebGL 2 capability testing.
- **WebGPU** — A utility module with basic WebGPU capability testing.

## Addons / Controls (9)

- **ArcballControls** — EventDispatcher → Controls →
- **DragControls** — EventDispatcher → Controls →
- **FirstPersonControls** — EventDispatcher → Controls →
- **FlyControls** — EventDispatcher → Controls →
- **MapControls** — EventDispatcher → Controls → OrbitControls →
- **OrbitControls** — EventDispatcher → Controls →
- **PointerLockControls** — EventDispatcher → Controls →
- **TrackballControls** — EventDispatcher → Controls →
- **TransformControls** — EventDispatcher → Controls →

## Addons / Csm (5)

- **CSM** — An implementation of Cascade Shadow Maps (CSM).
- **CSMFrustum** — Represents the frustum of a CSM instance.
- **CSMHelper** — EventDispatcher → Object3D → Group →
- **CSMShadowNode** — EventDispatcher → Node → ShadowBaseNode →
- **CSMShader** — CSMShader is an addon, and must be imported explicitly, see Installation#Addons.

## Addons / Curves (18)

- **CinquefoilKnot** — Curve →
- **DecoratedTorusKnot4a** — Curve →
- **DecoratedTorusKnot4b** — Curve →
- **DecoratedTorusKnot5a** — Curve →
- **DecoratedTorusKnot5c** — Curve →
- **FigureEightPolynomialKnot** — Curve →
- **GrannyKnot** — Curve →
- **HeartCurve** — Curve →
- **HelixCurve** — Curve →
- **KnotCurve** — Curve →
- **NURBSCurve** — Curve →
- **NURBSSurface** — This class represents a NURBS surface.
- **NURBSVolume** — This class represents a NURBS volume.
- **TorusKnot** — Curve →
- **TrefoilKnot** — Curve →
- **TrefoilPolynomialKnot** — Curve →
- **VivianiCurve** — Curve →
- **NURBSUtils** — NURBSUtils is an addon, and must be imported explicitly, see Installation#Addons.

## Addons / Effects (5)

- **AnaglyphEffect** — A class that creates an anaglyph effect using physically-correct off-axis stereo projection.
- **AsciiEffect** — A class that creates an ASCII effect.
- **OutlineEffect** — An outline effect for toon shaders.
- **ParallaxBarrierEffect** — A class that creates an parallax barrier effect.
- **StereoEffect** — A class that creates an stereo effect.

## Addons / Environments (3)

- **ColorEnvironment** — EventDispatcher → Object3D → Scene →
- **DebugEnvironment** — EventDispatcher → Object3D → Scene →
- **RoomEnvironment** — EventDispatcher → Object3D → Scene →

## Addons / Exporters (8)

- **DRACOExporter** — An exporter to compress geometry with the Draco library.
- **EXRExporter** — An exporter for EXR.
- **GLTFExporter** — An exporter for glTF 2.0.
- **KTX2Exporter** — An exporter for KTX2.
- **OBJExporter** — An exporter for OBJ.
- **PLYExporter** — An exporter for PLY.
- **STLExporter** — An exporter for STL.
- **USDZExporter** — An exporter for USDZ.

## Addons / Generators (15)

- **BenchGenerator** — A public street bench: timber slats carried on two cast-iron end frames that curl into armrests,
- **CarGenerator** — A low-poly car fleet with lofted bodies, circular wheel arches, curved windscreens and recessed
- **CityGenerator** — Lays out a grid of city blocks and fills each lot with a SkyscraperGenerator tower of its own seed,
- **FaceFrame** — A face's local ( u along edge, v up, n outward ) frame in world space.
- **ForestGenerator** — Carpets a TerrainGenerator with trees in a single instanced draw call. Each tree is a distorted
- **HydrantGenerator** — A classic cast-iron fire hydrant: a stout barrel on a flared footing, capped by a domed bonnet and
- **PersonGenerator** — A low-poly pedestrian crowd with shaped heads, jackets and lofted limbs. Two shared poses stand or
- **SidewalkGenerator** — Generates the raised sidewalk for a city's blocks: per block, a rounded-corner concrete slab rimmed
- **SkyscraperGenerator** — Generates intricate, tripartite "Beaux-Arts / Neo-Gothic" terracotta skyscrapers from a small set
- **StreetTreeGenerator** — A young street tree set in a curbside pit: a flared bark trunk rising through a cast-iron pit
- **StreetlightGenerator** — A NYC cobra-head streetlight: a tall tapered mast standing at the curb with a curved arm reaching
- **TerrainGenerator** — Bakes a procedural mountain range into a single mesh, returned in a THREE.Group. Domain-warped,
- **TrafficlightGenerator** — A NYC traffic signal: a round pole at the curb with a horizontal mast arm reaching out over the
- **TrashcanGenerator** — The NYC green wire-mesh litter basket: a slightly tapered drum with a heavy top rim, a foot ring
- **TreeGenerator** — Grows a procedural tree skeleton — trunk, branches and twigs, each swept as a tapered tube — and

## Addons / Geometries (9)

- **BoxLineGeometry** — EventDispatcher → BufferGeometry →
- **ConvexGeometry** — EventDispatcher → BufferGeometry →
- **DecalGeometry** — EventDispatcher → BufferGeometry →
- **LoftGeometry** — EventDispatcher → BufferGeometry →
- **ParametricGeometry** — EventDispatcher → BufferGeometry →
- **RoundedBoxGeometry** — EventDispatcher → BufferGeometry → BoxGeometry →
- **TeapotGeometry** — EventDispatcher → BufferGeometry →
- **TextGeometry** — EventDispatcher → BufferGeometry → ExtrudeGeometry →
- **ParametricFunctions** — ParametricFunctions is an addon, and must be imported explicitly, see Installation#Addons.

## Addons / Gpgpu (3)

- **BitonicSort** — Constructs a Bitonic Sort helper class.
- **CountingSort** — A reusable GPU counting sort.
- **PrefixSum** — A reusable GPU Prefix Sum which runs the most optimal prefix sum algorithm for the target device.

## Addons / Helpers (11)

- **AnimationPathHelper** — EventDispatcher → Object3D →
- **LightProbeGridHelperWebGL** — EventDispatcher → Object3D → Mesh → InstancedMesh →
- **LightProbeHelper** — EventDispatcher → Object3D → Mesh →
- **OctreeHelper** — EventDispatcher → Object3D → Line → LineSegments →
- **PositionalAudioHelper** — EventDispatcher → Object3D → Line →
- **RapierHelper** — EventDispatcher → Object3D → Line → LineSegments →
- **RectAreaLightHelper** — EventDispatcher → Object3D → Line →
- **TextureHelper** — EventDispatcher → Object3D → Mesh →
- **VertexNormalsHelper** — EventDispatcher → Object3D → Line → LineSegments →
- **VertexTangentsHelper** — EventDispatcher → Object3D → Line → LineSegments →
- **ViewHelper** — EventDispatcher → Object3D →

## Addons / Inspector (4)

- **ColorWheel** — ColorWheel.js - DaVinci Resolve style interactive Color Wheel control widget
- **LUT3DStyle** — LUT3DStyle.js - Unified CSS stylesheet module for 3D LUT Generator extension
- **Module** — Module.js - Base class for LUT 3D Generator Card Modules
- **Tab** — Tab class

## Addons / Interaction (1)

- **InteractionManager** — Manages interaction for 3D objects independently of the scene graph.

## Addons / Interactive (4)

- **HTMLMesh** — EventDispatcher → Object3D → Mesh →
- **InteractiveGroup** — EventDispatcher → Object3D → Group →
- **SelectionBox** — This class can be used to select 3D objects in a scene with a selection box. It is recommended to
- **SelectionHelper** — A helper for SelectionBox.

## Addons / Lighting (9)

- **ClusteredLighting** — Lighting →
- **DynamicLighting** — Lighting →
- **LightMapper** — Bakes indirect diffuse irradiance into a light map. The irradiance is defined by a function that
- **LightProbeGrid** — EventDispatcher → Object3D → Light →
- **LightProbeGridVoxelBaker** — Voxel-traced L2 Spherical Harmonic baker that populates a LightProbeGrid.
- **LightProbeGridWebGL** — A 3D grid of L2 Spherical Harmonic irradiance probes that provides position-dependent diffuse
- **RayTracedRadiosity** — Approximates diffuse global illumination with ray traced radiosity, as a source of irradiance for
- **VXGINode** — EventDispatcher → Node →
- **VXGIVolume** — Holds the voxel representation of a scene for VXGINode: an anisotropic opacity mip chain, a direct

## Addons / Lights (7)

- **LightProbeGenerator** — Utility class for creating instances of LightProbe.
- **RectAreaLightTexturesLib** — Texture library for RectAreaLight. This class holds the LTC BRDF data in data textures for further
- **RectAreaLightUniformsLib** — This class is only relevant when using RectAreaLight with WebGLRenderer.
- **SunLight** — EventDispatcher → Object3D → Light →
- **SunLightNode** — EventDispatcher → Node → LightingNode → AnalyticLightNode →
- **SunLightShadow** — LightShadow →
- **SunShadowNode** — EventDispatcher → Node → ShadowBaseNode → ShadowNode →

## Addons / Lines (7)

- **Line2** — EventDispatcher → Object3D → Mesh → LineSegments2 →
- **LineGeometry** — InstancedBufferGeometry → LineSegmentsGeometry →
- **LineMaterial** — EventDispatcher → Material → ShaderMaterial →
- **LineSegments2** — EventDispatcher → Object3D → Mesh →
- **LineSegmentsGeometry** — InstancedBufferGeometry →
- **Wireframe** — EventDispatcher → Object3D → Mesh →
- **WireframeGeometry2** — InstancedBufferGeometry → LineSegmentsGeometry →

## Addons / Loaders (55)

- **AMFLoader** — Loader →
- **BVHLoader** — Loader →
- **ColladaComposer** — ColladaComposer converts parsed library data into Three.js objects.
- **ColladaLoader** — Loader →
- **ColladaParser** — ColladaParser handles XML parsing and converts Collada XML to intermediate data structures.
- **DDSLoader** — Loader → CompressedTextureLoader →
- **DRACOLoader** — Loader →
- **EXRLoader** — Loader → DataTextureLoader →
- **FBXLoader** — Loader →
- **Font** — Class representing a font.
- **FontLoader** — Loader →
- **GCodeLoader** — Loader →
- **GLTFGaussianSplatLoaderExtension** — A glTF loader plugin for KHR_gaussian_splatting.
- **GLTFLoader** — Loader →
- **GaussianSplatPLYLoader** — Loader →
- **HDRCubeTextureLoader** — Loader →
- **HDRLoader** — Loader → DataTextureLoader →
- **IESLoader** — Loader →
- **JXLLoader** — Loader →
- **KMZLoader** — Loader →
- **KSPLATLoader** — Loader →
- **KTX2Loader** — Loader →
- **KTXLoader** — Loader → CompressedTextureLoader →
- **LDrawLoader** — Loader →
- **LUT3dlLoader** — Loader →
- **LUTCubeLoader** — Loader →
- **LUTImageLoader** — Loader →
- **LWOLoader** — Loader →
- **MD2Loader** — Loader →
- **MDDLoader** — Loader →
- **MTLLoader** — Loader →
- **MaterialXLoader** — Loader →
- **NRRDLoader** — Loader →
- **OBJLoader** — Loader →
- **PCDLoader** — Loader →
- **PDBLoader** — Loader →
- **PLYLoader** — Loader →
- **PVRLoader** — Loader → CompressedTextureLoader →
- **Rhino3dmLoader** — Loader →
- **SPLATLoader** — Loader →
- **SPZLoader** — Loader →
- **STLLoader** — Loader →
- **SVGLoader** — Loader →
- **TDSLoader** — Loader →
- **TGALoader** — Loader → DataTextureLoader →
- **TIFFLoader** — Loader → DataTextureLoader →
- **TTFLoader** — Loader →
- **ThreeMFLoader** — Loader →
- **USDComposer** — USDComposer handles scene composition from parsed USD data. This includes reference resolution,
- **USDLoader** — Loader →
- **UltraHDRLoader** — Loader →
- **VOXLoader** — Loader →
- **VRMLLoader** — Loader →
- **VTKLoader** — Loader →
- **XYZLoader** — Loader →

## Addons / Materials (2)

- **LDrawConditionalLineMaterial** — EventDispatcher → Material → ShaderMaterial →
- **WoodNodeMaterial** — Procedural wood material using TSL (Three.js Shading Language).

## Addons / Math (11)

- **Capsule** — A capsule is essentially a cylinder with hemispherical caps at both ends. It can be thought of as a
- **ColorConverter** — A utility class with helper functions for color conversion.
- **ConvexHull** — Can be used to compute the convex hull in 3D space for a given set of points. It is primarily
- **ImprovedNoise** — A utility class providing a 3D noise function.
- **Lut** — Represents a lookup table for colormaps. It is used to determine the color values from a range of
- **MeshSurfaceSampler** — Utility class for sampling weighted random points on the surface of a mesh.
- **OBB** — Represents an oriented bounding box (OBB) in 3D space.
- **Octree** — An octree is a hierarchical tree data structure used to partition a three-dimensional space by
- **SimplexNoise** — A utility class providing noise functions.
- **ColorSpaces** — Display-P3 color space.
- **Halton** — Returns an element of the Halton low-discrepancy sequence: the radical inverse of an index in a

## Addons / Misc (18)

- **ConvexObjectBreaker** — This class can be used to subdivide a convex Geometry object into pieces.
- **GPUComputationRenderer** — GPUComputationRenderer, based on SimulationRenderer by @zz85.
- **Gyroscope** — EventDispatcher → Object3D →
- **LoadingScreen** — A loading screen for the startup of an app. When shown, it follows the files loaded by the default
- **MD2Character** — This class represents a management component for animated MD2 character assets.
- **MD2CharacterComplex** — This class represents a management component for animated MD2 character assets. It provides a
- **MorphAnimMesh** — EventDispatcher → Object3D → Mesh →
- **MorphBlendMesh** — EventDispatcher → Object3D → Mesh →
- **RollerCoasterGeometry** — EventDispatcher → BufferGeometry →
- **RollerCoasterLiftersGeometry** — EventDispatcher → BufferGeometry →
- **RollerCoasterShadowGeometry** — EventDispatcher → BufferGeometry →
- **Sculptor** — Sculpts triangle meshes with adaptive topology.
- **SkyGeometry** — EventDispatcher → BufferGeometry →
- **TileCreasedNormalsPlugin** — A plugin for 3d-tiles-renderer that computes creased vertex normals for the geometry of each loaded
- **TreesGeometry** — EventDispatcher → BufferGeometry →
- **TubePainter** — This module can be used to paint tube-like meshes along a sequence of points. This module is used
- **Volume** — This class had been written to handle the output of the NRRDLoader. It contains a volume of data
- **VolumeSlice** — This class has been made to hold a slice of a volume data.

## Addons / Modifiers (5)

- **EdgeSplitModifier** — The modifier can be used to split faces at sharp edges. This allows to compute normals without
- **Flow** — A modifier for making meshes bend around curves.
- **InstancedFlow** — Flow →
- **SimplifyModifier** — This class can be used to modify a geometry by simplifying it. A typical use case for such a
- **TessellateModifier** — This class can be used to modify a geometry by breaking its edges if they are longer than maximum

## Addons / Objects (14)

- **GaussianSplat** — EventDispatcher → Object3D → Mesh →
- **GroundedSkybox** — EventDispatcher → Object3D → Mesh →
- **Impostor** — EventDispatcher → Object3D → Mesh →
- **Lensflare** — EventDispatcher → Object3D → Mesh →
- **LensflareElement** — Represents a single flare that can be added to a Lensflare container.
- **LensflareMesh** — EventDispatcher → Object3D → Mesh →
- **MarchingCubes** — EventDispatcher → Object3D → Mesh →
- **Reflector** — EventDispatcher → Object3D → Mesh →
- **ShadowMesh** — EventDispatcher → Object3D → Mesh →
- **Sky** — EventDispatcher → Object3D → Mesh →
- **SkyMesh** — EventDispatcher → Object3D → Mesh →
- **SkyNode** — EventDispatcher → Node →
- **Water** — EventDispatcher → Object3D → Mesh →
- **WaterMesh** — EventDispatcher → Object3D → Mesh →

## Addons / Physics (3)

- **AmmoPhysics** — Can be used to include Ammo.js as a Physics engine into three.js apps. The API can be initialized
- **JoltPhysics** — Can be used to include Jolt as a Physics engine into three.js apps. The API can be initialized via:
- **RapierPhysics** — Can be used to include Rapier as a Physics engine into three.js apps. The API can be initialized

## Addons / Pipelines (2)

- **MeshletDrawingPipeline** — StandardDrawingPipeline →
- **VisibilityBufferDrawingPipeline** — StandardDrawingPipeline → MeshletDrawingPipeline →

## Addons / Postprocessing (26)

- **AfterimagePass** — Pass →
- **BloomPass** — Pass →
- **BokehPass** — Pass →
- **ClearMaskPass** — Pass →
- **ClearPass** — Pass →
- **CubeTexturePass** — Pass →
- **DotScreenPass** — Pass →
- **EffectComposer** — Used to implement post-processing effects in three.js. The class manages a chain of post-processing
- **FXAAPass** — Pass → ShaderPass →
- **FilmPass** — Pass →
- **FullScreenQuad** — EventDispatcher → Object3D → Mesh →
- **GlitchPass** — Pass →
- **HalftonePass** — Pass →
- **LUTPass** — Pass → ShaderPass →
- **MaskPass** — Pass →
- **OutlinePass** — Pass →
- **OutputPass** — Pass →
- **Pass** — Abstract base class for all post processing passes.
- **RenderPass** — Pass →
- **RenderPixelatedPass** — Pass →
- **RenderTransitionPass** — Pass →
- **SMAAPass** — Pass →
- **SSAARenderPass** — Pass →
- **ShaderPass** — Pass →
- **TexturePass** — Pass →
- **UnrealBloomPass** — Pass →

## Addons / Renderers (8)

- **CSS2DObject** — EventDispatcher → Object3D →
- **CSS2DRenderer** — This renderer is a simplified version of CSS3DRenderer. The only transformations that are supported
- **CSS3DObject** — EventDispatcher → Object3D →
- **CSS3DRenderer** — This renderer can be used to apply hierarchical 3D transformations to DOM elements via the CSS3
- **CSS3DSprite** — EventDispatcher → Object3D → CSS3DObject →
- **Projector** — This class can project a given scene in 3D space into a 2D representation used for rendering with a
- **SVGObject** — EventDispatcher → Object3D →
- **SVGRenderer** — This renderer an be used to render geometric data using SVG. The produced vector graphics are

## Addons / Shaders (35)

- **AfterimageShader** — AfterimageShader is an addon, and must be imported explicitly, see Installation#Addons.
- **BleachBypassShader** — BleachBypassShader is an addon, and must be imported explicitly, see Installation#Addons.
- **BokehShader** — BokehShader is an addon, and must be imported explicitly, see Installation#Addons.
- **BokehShader2** — BokehShader2 is an addon, and must be imported explicitly, see Installation#Addons.
- **BrightnessContrastShader** — BrightnessContrastShader is an addon, and must be imported explicitly, see Installation#Addons.
- **ColorCorrectionShader** — ColorCorrectionShader is an addon, and must be imported explicitly, see Installation#Addons.
- **ColorifyShader** — ColorifyShader is an addon, and must be imported explicitly, see Installation#Addons.
- **ConvolutionShader** — ConvolutionShader is an addon, and must be imported explicitly, see Installation#Addons.
- **CopyShader** — CopyShader is an addon, and must be imported explicitly, see Installation#Addons.
- **DigitalGlitch** — DigitalGlitch is an addon, and must be imported explicitly, see Installation#Addons.
- **DotScreenShader** — DotScreenShader is an addon, and must be imported explicitly, see Installation#Addons.
- **FXAAShader** — FXAAShader is an addon, and must be imported explicitly, see Installation#Addons.
- **FilmShader** — FilmShader is an addon, and must be imported explicitly, see Installation#Addons.
- **FocusShader** — FocusShader is an addon, and must be imported explicitly, see Installation#Addons.
- **HalftoneShader** — HalftoneShader is an addon, and must be imported explicitly, see Installation#Addons.
- **HorizontalBlurShader** — HorizontalBlurShader is an addon, and must be imported explicitly, see Installation#Addons.
- **HorizontalTiltShiftShader** — HorizontalTiltShiftShader is an addon, and must be imported explicitly, see Installation#Addons.
- **HueSaturationShader** — HueSaturationShader is an addon, and must be imported explicitly, see Installation#Addons.
- **KaleidoShader** — KaleidoShader is an addon, and must be imported explicitly, see Installation#Addons.
- **LuminosityHighPassShader** — LuminosityHighPassShader is an addon, and must be imported explicitly, see Installation#Addons.
- **LuminosityShader** — LuminosityShader is an addon, and must be imported explicitly, see Installation#Addons.
- **MirrorShader** — MirrorShader is an addon, and must be imported explicitly, see Installation#Addons.
- **OutputShader** — OutputShader is an addon, and must be imported explicitly, see Installation#Addons.
- **RGBShiftShader** — RGBShiftShader is an addon, and must be imported explicitly, see Installation#Addons.
- **SMAAShader** — SMAAShader is an addon, and must be imported explicitly, see Installation#Addons.
- **SepiaShader** — SepiaShader is an addon, and must be imported explicitly, see Installation#Addons.
- **SobelOperatorShader** — SobelOperatorShader is an addon, and must be imported explicitly, see Installation#Addons.
- **TechnicolorShader** — TechnicolorShader is an addon, and must be imported explicitly, see Installation#Addons.
- **ToonShader** — ToonShader is an addon, and must be imported explicitly, see Installation#Addons.
- **TriangleBlurShader** — TriangleBlurShader is an addon, and must be imported explicitly, see Installation#Addons.
- **VelocityShader** — VelocityShader is an addon, and must be imported explicitly, see Installation#Addons.
- **VerticalBlurShader** — VerticalBlurShader is an addon, and must be imported explicitly, see Installation#Addons.
- **VerticalTiltShiftShader** — VerticalTiltShiftShader is an addon, and must be imported explicitly, see Installation#Addons.
- **VignetteShader** — VignetteShader is an addon, and must be imported explicitly, see Installation#Addons.
- **VolumeShader** — VolumeShader is an addon, and must be imported explicitly, see Installation#Addons.

## Addons / TSL (54)

- **AfterImageNode** — EventDispatcher → Node →
- **AmbientLightDataNode** — EventDispatcher → Node →
- **AnaglyphPassNode** — EventDispatcher → Node → PassNode → StereoCompositePassNode →
- **BilateralBlurNode** — EventDispatcher → Node →
- **BloomNode** — EventDispatcher → Node →
- **ChromaticAberrationNode** — EventDispatcher → Node →
- **ClusteredLightsNode** — EventDispatcher → Node → LightsNode →
- **DenoiseNode** — EventDispatcher → Node →
- **DepthOfFieldNode** — EventDispatcher → Node →
- **DirectionalLightDataNode** — EventDispatcher → Node →
- **DotScreenNode** — EventDispatcher → Node →
- **DynamicLightsNode** — EventDispatcher → Node → LightsNode →
- **FSR1Node** — EventDispatcher → Node →
- **FXAANode** — EventDispatcher → Node →
- **FilmNode** — EventDispatcher → Node →
- **GTAONode** — EventDispatcher → Node →
- **GaussianBlurNode** — EventDispatcher → Node →
- **GodraysNode** — EventDispatcher → Node →
- **HemisphereLightDataNode** — EventDispatcher → Node →
- **LensflareNode** — EventDispatcher → Node →
- **Lut3DNode** — EventDispatcher → Node →
- **OITPassNode** — EventDispatcher → Node → PassNode →
- **OutlineNode** — EventDispatcher → Node →
- **ParallaxBarrierPassNode** — EventDispatcher → Node → PassNode → StereoCompositePassNode →
- **PixelationPassNode** — EventDispatcher → Node → PassNode →
- **PointLightDataNode** — EventDispatcher → Node →
- **RGBShiftNode** — EventDispatcher → Node →
- **RecurrentDenoiseNode** — EventDispatcher → Node →
- **ReprojectedBeautyNode** — EventDispatcher → Node → SampleNode →
- **RetroPassNode** — EventDispatcher → Node → PassNode →
- **SMAANode** — EventDispatcher → Node →
- **SSAAPassNode** — EventDispatcher → Node → PassNode →
- **SSAONode** — EventDispatcher → Node →
- **SSGINode** — EventDispatcher → Node →
- **SSRNode** — EventDispatcher → Node →
- **SSSNode** — EventDispatcher → Node →
- **SharpenNode** — EventDispatcher → Node →
- **SobelOperatorNode** — EventDispatcher → Node →
- **SpotLightDataNode** — EventDispatcher → Node →
- **StereoCompositePassNode** — EventDispatcher → Node → PassNode →
- **StereoPassNode** — EventDispatcher → Node → PassNode →
- **TAAUNode** — EventDispatcher → Node →
- **TRAANode** — EventDispatcher → Node →
- **TemporalReprojectNode** — EventDispatcher → Node →
- **TileShadowNode** — EventDispatcher → Node → ShadowBaseNode →
- **TileShadowNodeHelper** — EventDispatcher → Object3D → Group →
- **TransitionNode** — EventDispatcher → Node →
- **WebGLNodesHandler** — Compatibility loader and builder for TSL Node materials in WebGLRenderer.
- **Bayer** — Bayer is an addon, and must be imported explicitly, see Installation#Addons.
- **GroundedSkybox** — GroundedSkybox is an addon, and must be imported explicitly, see Installation#Addons.
- **ImpostorUtils** — ImpostorUtils is an addon, and must be imported explicitly, see Installation#Addons.
- **Raymarching** — Raymarching is an addon, and must be imported explicitly, see Installation#Addons.
- **SoftParticles** — SoftParticles is an addon, and must be imported explicitly, see Installation#Addons.
- **VoronoiNoise** — VoronoiNoise is an addon, and must be imported explicitly, see Installation#Addons.

## Addons / Textures (1)

- **FlakesTexture** — Utility class for generating a flakes texture image. This image might be used as a normal map to

## Addons / Transpiler (1)

- **Transpiler** — A class that transpiles shader code from one language into another.

## Addons / Utils (19)

- **GutterFillGenerator** — Fills the gutters of a baked map: the texels outside the charts of a UV atlas, e.g. of a light map
- **ImpostorAtlas** — The views of an object baked into atlases, drawn by impostors: azimuths views around the y axis of
- **LDrawUtils** — Utility class for LDraw models.
- **SceneOptimizer** — This class can be used to optimized scenes by converting individual meshes into BatchedMesh. This
- **SeamStitchGenerator** — Stitches the seams of a baked map, e.g. of a light map or an ambient occlusion map. Where a smooth
- **ShadowMapViewer** — This is a helper for visualising a given light's shadow map. It works for shadow casting lights:
- **WorkerPool** — A simple pool for managing Web Workers.
- **BufferGeometryUtils** — BufferGeometryUtils is an addon, and must be imported explicitly, see Installation#Addons.
- **CameraUtils** — CameraUtils is an addon, and must be imported explicitly, see Installation#Addons.
- **ColorUtils** — ColorUtils is an addon, and must be imported explicitly, see Installation#Addons.
- **GeometryCompressionUtils** — GeometryCompressionUtils is an addon, and must be imported explicitly, see Installation#Addons.
- **GeometryUtils** — GeometryUtils is an addon, and must be imported explicitly, see Installation#Addons.
- **MeshletGeometryUtils** — MeshletGeometryUtils is an addon, and must be imported explicitly, see Installation#Addons.
- **SceneUtils** — SceneUtils is an addon, and must be imported explicitly, see Installation#Addons.
- **SkeletonUtils** — SkeletonUtils is an addon, and must be imported explicitly, see Installation#Addons.
- **SortUtils** — SortUtils is an addon, and must be imported explicitly, see Installation#Addons.
- **UVsDebug** — UVsDebug is an addon, and must be imported explicitly, see Installation#Addons.
- **WebGLTextureUtils** — WebGLTextureUtils is an addon, and must be imported explicitly, see Installation#Addons.
- **WebGPUTextureUtils** — WebGPUTextureUtils is an addon, and must be imported explicitly, see Installation#Addons.

## Addons / Webxr (14)

- **ARButton** — A utility class for creating a button that allows to initiate immersive AR sessions based on WebXR.
- **OculusHandModel** — EventDispatcher → Object3D →
- **OculusHandPointerModel** — EventDispatcher → Object3D →
- **VRButton** — A utility class for creating a button that allows to initiate immersive VR sessions based on WebXR.
- **XRButton** — A utility class for creating a button that allows to initiate immersive XR sessions based on WebXR.
- **XRControllerModel** — EventDispatcher → Object3D →
- **XRControllerModelFactory** — Allows to create controller models for WebXR controllers that can be added as a visual
- **XREstimatedLight** — EventDispatcher → Object3D → Group →
- **XRHandMeshModel** — Represents one of the hand model types XRHandModelFactory might produce depending on the selected
- **XRHandModel** — EventDispatcher → Object3D →
- **XRHandModelFactory** — Similar to XRControllerModelFactory, this class allows to create hand models for WebXR controllers
- **XRHandPrimitiveModel** — Represents one of the hand model types XRHandModelFactory might produce depending on the selected
- **XRPlanes** — EventDispatcher → Object3D →
- **Text2D** — Text2D is an addon, and must be imported explicitly, see Installation#Addons.

## TSL (1)

- **Break** — A small value used to handle floating-point precision errors.

## Global (1)

- **ACESFilmicToneMapping** — ACES Filmic tone mapping.
