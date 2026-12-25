# Godot demo finder

Each project has a [screen check](godot-demo-play.json) and a separate [trial record](godot-demo-trials.json) keyed by its exact directory. Use the [guide](godot-demo-workflow.md#read-the-screen-check) to retrieve only relevant actions, observations, implementation files, adaptation ideas and game-specific retests. Gallery availability, engine trials and visible responses are independent.

This directory covers 140 projects at [64e8cd6dd1](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e). The [live web gallery](https://godotengine.github.io/godot-demo-projects/) listed 93 matching paths at review. Web availability is a discovery hint. It does not establish compatibility or a successful run.

Use the [workflow](godot-demo-workflow.md) and query [the local index](godot-demo-index.json) by topic or search term. Read only the selected projects. Original directories distinguish counterpart projects in 2D, 3D, GDScript and C#. “Local” means no matching gallery entry at review.

| Topic | Projects | Web listed | Local | First check |
|---|---:|---:|---:|---|
| [Combat and spawning](#combat) | 6 | 4 | 2 | Replay one spawn wave and compare entity counts, contact events and cleanup. |
| [Movement and physics](#movement) | 15 | 12 | 3 | Compare collisions, state transitions and recovery at two tick rates. |
| [Maps and navigation](#maps) | 11 | 8 | 3 | Edit a boundary and test reachability, collision and regeneration. |
| [Animation and feedback](#animation) | 7 | 7 | 0 | Replay a transition and interruption at game scale. Check pose, timing and cancellation. |
| [Lighting, shaders and drawing](#rendering) | 23 | 15 | 8 | Compare the same scene on target renderers. Check visual fallback and shader cost. |
| [Rendering performance](#performance) | 4 | 2 | 2 | Measure presented frame times in a matched native build and inspect quality transitions. |
| [Interface and settings](#interface) | 11 | 11 | 0 | Exercise focus, scaling, state restoration and text clipping at target sizes. |
| [Localization and accessibility](#localization) | 7 | 5 | 2 | Check a long string, missing glyph, mirrored layout and accessible equivalent. |
| [Audio and rhythm](#audio) | 8 | 7 | 1 | Measure synchronization, pause and latency on the target device. Respect recording permissions. |
| [Controls and devices](#input) | 6 | 5 | 1 | Switch devices mid-action and verify remapping, cancellation and reconnect. |
| [RPG and persistence](#progress) | 4 | 3 | 1 | Save, restore, then test interrupted writes and compatibility with earlier data. |
| [Scene flow and threading](#loading) | 4 | 3 | 1 | Repeat scene changes, cancel loading and verify pause and teardown. |
| [Platform integration](#platform) | 7 | 3 | 4 | Check permissions and release packaging. Keep test services separate from live accounts. |
| [Network multiplayer](#multiplayer) | 8 | 0 | 8 | Use isolated peers and test authority, disconnects and reconnects under delay. |
| [Cameras, viewports and transforms](#viewports) | 9 | 7 | 2 | Verify coordinates, focus and player input ownership across views at two aspect ratios. |
| [XR interaction](#xr) | 10 | 1 | 9 | Test tracking loss, recentering, comfort and unsupported-device behavior on hardware. |

## combat

- [Bullet Shower](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/bullet_shower) · `2d/bullet_shower` · bullets projectile servers stress · [Web](https://godotengine.github.io/godot-demo-projects/2d/bullet_shower/)
- [Dodge the Creeps](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/dodge_the_creeps) · `2d/dodge_the_creeps` · survival arcade spawning · [Web](https://godotengine.github.io/godot-demo-projects/2d/dodge_the_creeps/)
- [Instancing Demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/instancing) · `2d/instancing` · spawn scenes · [Web](https://godotengine.github.io/godot-demo-projects/2d/instancing/)
- [Squash the Creeps (3D)](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/squash_the_creeps) · `3d/squash_the_creeps` · enemy stomp spawn · [Web](https://godotengine.github.io/godot-demo-projects/3d/squash_the_creeps/)
- [Dodge the Creeps with C#](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/mono/dodge_the_creeps) · `mono/dodge_the_creeps` · survival arcade spawning · Local
- [Squash the Creeps (3D)](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/mono/squash_the_creeps) · `mono/squash_the_creeps` · enemy stomp spawn · Local

## movement

- [Hierarchical Finite State Machine](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/finite_state_machine) · `2d/finite_state_machine` · player AI state stack · [Web](https://godotengine.github.io/godot-demo-projects/2d/finite_state_machine/)
- [Kinematic Character 2D](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/kinematic_character) · `2d/kinematic_character` · slide movement · [Web](https://godotengine.github.io/godot-demo-projects/2d/kinematic_character/)
- [Physics Platformer](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/physics_platformer) · `2d/physics_platformer` · jump rigidbody · [Web](https://godotengine.github.io/godot-demo-projects/2d/physics_platformer/)
- [2D Physics Tests](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/physics_tests) · `2d/physics_tests` · collision regression · Local
- [2D Platformer](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/platformer) · `2d/platformer` · jump character · [Web](https://godotengine.github.io/godot-demo-projects/2d/platformer/)
- [Pong with GDScript](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/pong) · `2d/pong` · arcade local ball · [Web](https://godotengine.github.io/godot-demo-projects/2d/pong/)
- [Kinematic Character 3D](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/kinematic_character) · `3d/kinematic_character` · slide movement · [Web](https://godotengine.github.io/godot-demo-projects/3d/kinematic_character/)
- [Physics Interpolation](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/physics_interpolation) · `3d/physics_interpolation` · tick smoothing · [Web](https://godotengine.github.io/godot-demo-projects/3d/physics_interpolation/)
- [3D Physics Tests](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/physics_tests) · `3d/physics_tests` · collision regression · Local
- [Platformer 3D](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/platformer) · `3d/platformer` · jump camera · [Web](https://godotengine.github.io/godot-demo-projects/3d/platformer/)
- [Ragdoll Physics](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/ragdoll_physics) · `3d/ragdoll_physics` · bones collision · [Web](https://godotengine.github.io/godot-demo-projects/3d/ragdoll_physics/)
- [RigidBody Character 3D](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/rigidbody_character) · `3d/rigidbody_character` · force control · [Web](https://godotengine.github.io/godot-demo-projects/3d/rigidbody_character/)
- [3D Soft Body Physics](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/soft_body_physics) · `3d/soft_body_physics` · deformation cloth · [Web](https://godotengine.github.io/godot-demo-projects/3d/soft_body_physics/)
- [Truck Town](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/truck_town) · `3d/truck_town` · vehicles driving · [Web](https://godotengine.github.io/godot-demo-projects/3d/truck_town/)
- [Pong with C#](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/mono/pong) · `mono/pong` · arcade local ball · Local

## maps

- [Dynamic TileMap Layers](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/dynamic_tilemap_layers) · `2d/dynamic_tilemap_layers` · tilemaplayer terrain runtime · [Web](https://godotengine.github.io/godot-demo-projects/2d/dynamic_tilemap_layers/)
- [Hexagonal Game](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/hexagonal_map) · `2d/hexagonal_map` · hex grid strategy · [Web](https://godotengine.github.io/godot-demo-projects/2d/hexagonal_map/)
- [Isometric Game](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/isometric) · `2d/isometric` · diamond grid · [Web](https://godotengine.github.io/godot-demo-projects/2d/isometric/)
- [Navigation Polygon 2D](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/navigation) · `2d/navigation` · pathfinding polygon · [Web](https://godotengine.github.io/godot-demo-projects/2d/navigation/)
- [Grid-based Navigation with AStarGrid2D](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/navigation_astar) · `2d/navigation_astar` · pathfinding tile grid · [Web](https://godotengine.github.io/godot-demo-projects/2d/navigation_astar/)
- [Navigation Mesh Chunks 2D](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/navigation_mesh_chunks) · `2d/navigation_mesh_chunks` · pathfinding streaming seams · Local
- [Constructive Solid Geometry (CSG)](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/csg) · `3d/csg` · blockout boolean · [Web](https://godotengine.github.io/godot-demo-projects/3d/csg/)
- [3D Navigation](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/navigation) · `3d/navigation` · pathfinding agents · [Web](https://godotengine.github.io/godot-demo-projects/3d/navigation/)
- [Navigation Mesh Chunks 3D](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/navigation_mesh_chunks) · `3d/navigation_mesh_chunks` · pathfinding streaming seams · Local
- [Voxel Game](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/voxel) · `3d/voxel` · blocks terrain · [Web](https://godotengine.github.io/godot-demo-projects/3d/voxel/)
- [Large World Coordinates](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/misc/large_world_coordinates) · `misc/large_world_coordinates` · precision coordinates · Local

## animation

- [2D Particles](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/particles) · `2d/particles` · vfx emitter · [Web](https://godotengine.github.io/godot-demo-projects/2d/particles/)
- [Skeleton2D Demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/skeleton) · `2d/skeleton` · bones rig · [Web](https://godotengine.github.io/godot-demo-projects/2d/skeleton/)
- [Tween Interpolation](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/tween) · `2d/tween` · easing transitions · [Web](https://godotengine.github.io/godot-demo-projects/2d/tween/)
- [3D Inverse Kinematics](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/ik) · `3d/ik` · bones limbs · [Web](https://godotengine.github.io/godot-demo-projects/3d/ik/)
- [3D Particles](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/particles) · `3d/particles` · vfx emitter · [Web](https://godotengine.github.io/godot-demo-projects/3d/particles/)
- [3D Sprites and Animated Sprites](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/sprites) · `3d/sprites` · billboard sprite · [Web](https://godotengine.github.io/godot-demo-projects/3d/sprites/)
- [3D Trails](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/trails) · `3d/trails` · motion streaks · [Web](https://godotengine.github.io/godot-demo-projects/3d/trails/)

## rendering

- [Custom drawing in 2D](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/custom_drawing) · `2d/custom_drawing` · canvas primitives · [Web](https://godotengine.github.io/godot-demo-projects/2d/custom_drawing/)
- [Drawable Textures](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/drawable_textures) · `2d/drawable_textures` · paint pixels · [Web](https://godotengine.github.io/godot-demo-projects/2d/drawable_textures/)
- [Glow for 2D](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/glow) · `2d/glow` · bloom HDR · [Web](https://godotengine.github.io/godot-demo-projects/2d/glow/)
- [2D Lights as Mask](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/light2d_as_mask) · `2d/light2d_as_mask` · light masking · [Web](https://godotengine.github.io/godot-demo-projects/2d/light2d_as_mask/)
- [2D Lights and Shadows](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/lights_and_shadows) · `2d/lights_and_shadows` · occlusion shadows · [Web](https://godotengine.github.io/godot-demo-projects/2d/lights_and_shadows/)
- [2D Polygons and Lines](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/polygons_lines) · `2d/polygons_lines` · geometry shapes · [Web](https://godotengine.github.io/godot-demo-projects/2d/polygons_lines/)
- [Screen Space Shaders](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/screen_space_shaders) · `2d/screen_space_shaders` · post processing · [Web](https://godotengine.github.io/godot-demo-projects/2d/screen_space_shaders/)
- [Sprite Shaders](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/sprite_shaders) · `2d/sprite_shaders` · outline material · [Web](https://godotengine.github.io/godot-demo-projects/2d/sprite_shaders/)
- [3D Anti-Aliasing](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/antialiasing) · `3d/antialiasing` · edges quality · [Web](https://godotengine.github.io/godot-demo-projects/3d/antialiasing/)
- [Decals](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/decals) · `3d/decals` · impact marks · Local
- [Global Illumination](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/global_illumination) · `3d/global_illumination` · indirect light · [Web](https://godotengine.github.io/godot-demo-projects/3d/global_illumination/)
- [3D Lights and Shadows](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/lights_and_shadows) · `3d/lights_and_shadows` · shadow quality · [Web](https://godotengine.github.io/godot-demo-projects/3d/lights_and_shadows/)
- [Material Testers](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/material_testers) · `3d/material_testers` · surface preview · [Web](https://godotengine.github.io/godot-demo-projects/3d/material_testers/)
- [Physical Light and Camera Units](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/physical_light_camera_units) · `3d/physical_light_camera_units` · exposure intensity · Local
- [Procedural Materials](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/procedural_materials) · `3d/procedural_materials` · surface generation · [Web](https://godotengine.github.io/godot-demo-projects/3d/procedural_materials/)
- [3D Sky Shaders](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/sky_shaders) · `3d/sky_shaders` · sky environment · Local
- [Tonemapping and Color Correction](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/tonemap_color_correction) · `3d/tonemap_color_correction` · exposure grading · [Web](https://godotengine.github.io/godot-demo-projects/3d/tonemap_color_correction/)
- [Volumetric Fog](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/volumetric_fog) · `3d/volumetric_fog` · atmosphere · Local
- [Compute Shader Heightmap](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/compute/heightmap) · `compute/heightmap` · terrain GPU · Local
- [Compositor Effects (Post-Processing)](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/compute/post_shader) · `compute/post_shader` · post processing GPU · Local
- [Compute Texture](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/compute/texture) · `compute/texture` · GPU image · Local
- [HDR Output](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/misc/hdr_output) · `misc/hdr_output` · display luminance · Local
- [Noise Viewer](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/misc/noise_viewer) · `misc/noise_viewer` · procedural preview · [Web](https://godotengine.github.io/godot-demo-projects/misc/noise_viewer/)

## performance

- [Occlusion Culling and Mesh LOD](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/occlusion_culling_mesh_lod) · `3d/occlusion_culling_mesh_lod` · culling optimization · Local
- [Variable Rate Shading](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/variable_rate_shading) · `3d/variable_rate_shading` · VRS GPU · Local
- [Visibility Ranges (HLOD)](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/visibility_ranges) · `3d/visibility_ranges` · distance optimization · [Web](https://godotengine.github.io/godot-demo-projects/3d/visibility_ranges/)
- [3D Resolution Scaling](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/viewport/3d_scaling) · `viewport/3d_scaling` · resolution optimization · [Web](https://godotengine.github.io/godot-demo-projects/viewport/3d_scaling/)

## interface

- [3D Graphics Settings](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/graphics_settings) · `3d/graphics_settings` · options video restart resolution · [Web](https://godotengine.github.io/godot-demo-projects/3d/graphics_settings/)
- [3D Labels and Texts](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/labels_and_texts) · `3d/labels_and_texts` · world space text · [Web](https://godotengine.github.io/godot-demo-projects/3d/labels_and_texts/)
- [3D Waypoints](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/3d/waypoints) · `3d/waypoints` · world marker projection · [Web](https://godotengine.github.io/godot-demo-projects/3d/waypoints/)
- [Control Gallery](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/gui/control_gallery) · `gui/control_gallery` · widgets menu · [Web](https://godotengine.github.io/godot-demo-projects/gui/control_gallery/)
- [Custom Splash Screen](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/gui/custom_splash_screen) · `gui/custom_splash_screen` · boot startup · [Web](https://godotengine.github.io/godot-demo-projects/gui/custom_splash_screen/)
- [Drag and Drop (GUI)](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/gui/drag_and_drop) · `gui/drag_and_drop` · inventory slots · [Web](https://godotengine.github.io/godot-demo-projects/gui/drag_and_drop/)
- [GD Paint](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/gui/gd_paint) · `gui/gd_paint` · drawing canvas · [Web](https://godotengine.github.io/godot-demo-projects/gui/gd_paint/)
- [Multiple Resolutions and Aspect Ratios](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/gui/multiple_resolutions) · `gui/multiple_resolutions` · responsive layout · [Web](https://godotengine.github.io/godot-demo-projects/gui/multiple_resolutions/)
- [Rich Text Label with BBCode](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/gui/rich_text_bbcode) · `gui/rich_text_bbcode` · markup formatting · [Web](https://godotengine.github.io/godot-demo-projects/gui/rich_text_bbcode/)
- [GUI Theming Override](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/gui/theming_override) · `gui/theming_override` · style theme · [Web](https://godotengine.github.io/godot-demo-projects/gui/theming_override/)
- [RegEx (Regular Expressions)](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/gui/regex) · `gui/regex` · text parsing · [Web](https://godotengine.github.io/godot-demo-projects/gui/regex/)

## localization

- [Text-to-Speech Demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/audio/text_to_speech) · `audio/text_to_speech` · screen reader speech · Local
- [UI Accessibility](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/gui/accessibility) · `gui/accessibility` · screen reader focus · Local
- [BiDI and Font Features Demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/gui/bidi_and_font_features) · `gui/bidi_and_font_features` · rtl typography · [Web](https://godotengine.github.io/godot-demo-projects/gui/bidi_and_font_features/)
- [Multi-channel Signed Distance Field Font Demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/gui/msdf_font) · `gui/msdf_font` · typography scale · [Web](https://godotengine.github.io/godot-demo-projects/gui/msdf_font/)
- [Pseudolocalization Demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/gui/pseudolocalization) · `gui/pseudolocalization` · expansion translation · [Web](https://godotengine.github.io/godot-demo-projects/gui/pseudolocalization/)
- [GUI Translation Demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/gui/translation) · `gui/translation` · language locale · [Web](https://godotengine.github.io/godot-demo-projects/gui/translation/)
- [UI Mirroring Demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/gui/ui_mirroring) · `gui/ui_mirroring` · rtl layout · [Web](https://godotengine.github.io/godot-demo-projects/gui/ui_mirroring/)

## audio

- [Audio Effects demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/audio/audio_effects) · `audio/audio_effects` · bus filters · [Web](https://godotengine.github.io/godot-demo-projects/audio/audio_effects/)
- [Audio BPM Sync](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/audio/bpm_sync) · `audio/bpm_sync` · beat timing · [Web](https://godotengine.github.io/godot-demo-projects/audio/bpm_sync/)
- [Audio Device Changer](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/audio/device_changer) · `audio/device_changer` · output switching · Local
- [Audio Generator](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/audio/generator) · `audio/generator` · waveform synthesis · [Web](https://godotengine.github.io/godot-demo-projects/audio/generator/)
- [Audio Mic Record](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/audio/mic_record) · `audio/mic_record` · microphone capture · [Web](https://godotengine.github.io/godot-demo-projects/audio/mic_record/)
- [MIDI Piano](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/audio/midi_piano) · `audio/midi_piano` · instrument input · [Web](https://godotengine.github.io/godot-demo-projects/audio/midi_piano/)
- [Rhythm Game](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/audio/rhythm_game) · `audio/rhythm_game` · latency synchronization · [Web](https://godotengine.github.io/godot-demo-projects/audio/rhythm_game/)
- [Audio Spectrum](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/audio/spectrum) · `audio/spectrum` · frequency visualization · [Web](https://godotengine.github.io/godot-demo-projects/audio/spectrum/)

## input

- [GUI Input Mapping](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/gui/input_mapping) · `gui/input_mapping` · rebind keys persistence · [Web](https://godotengine.github.io/godot-demo-projects/gui/input_mapping/)
- [Graphics Tablet Input](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/misc/graphics_tablet_input) · `misc/graphics_tablet_input` · stylus pressure · [Web](https://godotengine.github.io/godot-demo-projects/misc/graphics_tablet_input/)
- [Joypads Demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/misc/joypads) · `misc/joypads` · controller gamepad · [Web](https://godotengine.github.io/godot-demo-projects/misc/joypads/)
- [Multitouch Cubes Demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/mobile/multitouch_cubes) · `mobile/multitouch_cubes` · touch interaction · [Web](https://godotengine.github.io/godot-demo-projects/mobile/multitouch_cubes/)
- [Multitouch View with GDScript](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/mobile/multitouch_view) · `mobile/multitouch_view` · touch gestures · [Web](https://godotengine.github.io/godot-demo-projects/mobile/multitouch_view/)
- [Mobile Sensors Demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/mobile/sensors) · `mobile/sensors` · accelerometer gyroscope · Local

## progress

- [Role Playing Game](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/role_playing_game) · `2d/role_playing_game` · JRPG grid dialogue battle · [Web](https://godotengine.github.io/godot-demo-projects/2d/role_playing_game/)
- [Autoload Demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/loading/autoload) · `loading/autoload` · global singleton state · [Web](https://godotengine.github.io/godot-demo-projects/loading/autoload/)
- [Run-time File Saving and Loading](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/loading/runtime_save_load) · `loading/runtime_save_load` · external files zip · Local
- [Saving and Loading (Serialization)](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/loading/serialization) · `loading/serialization` · save game config data · [Web](https://godotengine.github.io/godot-demo-projects/loading/serialization/)

## loading

- [Threaded Loading](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/loading/load_threaded) · `loading/load_threaded` · background progress · [Web](https://godotengine.github.io/godot-demo-projects/loading/load_threaded/)
- [Scene Changer](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/loading/scene_changer) · `loading/scene_changer` · transition scene · [Web](https://godotengine.github.io/godot-demo-projects/loading/scene_changer/)
- [Loading with Threads](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/loading/threads) · `loading/threads` · worker thread · Local
- [Pause Demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/misc/pause) · `misc/pause` · pause menu · [Web](https://godotengine.github.io/godot-demo-projects/misc/pause/)

## platform

- [Custom Logging](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/misc/custom_logging) · `misc/custom_logging` · debug logs · Local
- [Window Management](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/misc/multiple_windows) · `misc/multiple_windows` · multiwindow · [Web](https://godotengine.github.io/godot-demo-projects/misc/multiple_windows/)
- [Operating System Testing](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/misc/os_test) · `misc/os_test` · system information · [Web](https://godotengine.github.io/godot-demo-projects/misc/os_test/)
- [Window Management](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/misc/window_management) · `misc/window_management` · window modes · [Web](https://godotengine.github.io/godot-demo-projects/misc/window_management/)
- [Godot Google Play Billing Demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/mobile/android_iap) · `mobile/android_iap` · purchase billing · Local
- [Android IAP with C#](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/mono/android_iap) · `mono/android_iap` · purchase billing · Local
- [Plugin Demos](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/plugins) · `plugins` · editor extensions · Local

## multiplayer

- [Pong Multiplayer with C#](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/mono/multiplayer_pong) · `mono/multiplayer_pong` · host client ball · Local
- [Multiplayer Bomber](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/networking/multiplayer_bomber) · `networking/multiplayer_bomber` · host join bomb · Local
- [Pong Multiplayer](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/networking/multiplayer_pong) · `networking/multiplayer_pong` · host client ball · Local
- [WebRTC Minimal](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/networking/webrtc_minimal) · `networking/webrtc_minimal` · peer connection · Local
- [WebSocket signaling server/client for WebRTC](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/networking/webrtc_signaling) · `networking/webrtc_signaling` · peer negotiation · Local
- [WebSocket Chat](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/networking/websocket_chat) · `networking/websocket_chat` · chat messages · Local
- [WebSocket Minimal](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/networking/websocket_minimal) · `networking/websocket_minimal` · socket connection · Local
- [WebSocket Multiplayer](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/networking/websocket_multiplayer) · `networking/websocket_multiplayer` · socket peers · Local

## viewports

- [2.5D Demo Project with GDScript](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/misc/2.5d) · `misc/2.5d` · hybrid camera · [Web](https://godotengine.github.io/godot-demo-projects/misc/2.5d/)
- [Matrix Transform](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/misc/matrix_transform) · `misc/matrix_transform` · geometry transform · Local
- [2.5D Demo Project with C#](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/mono/2.5d) · `mono/2.5d` · hybrid camera · Local
- [2D in 3D](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/viewport/2d_in_3d) · `viewport/2d_in_3d` · embedded surface · [Web](https://godotengine.github.io/godot-demo-projects/viewport/2d_in_3d/)
- [3D in 2D](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/viewport/3d_in_2d) · `viewport/3d_in_2d` · embedded world · [Web](https://godotengine.github.io/godot-demo-projects/viewport/3d_in_2d/)
- [Dynamic Split Screen](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/viewport/dynamic_split_screen) · `viewport/dynamic_split_screen` · local multiplayer camera · [Web](https://godotengine.github.io/godot-demo-projects/viewport/dynamic_split_screen/)
- [GUI in 3D](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/viewport/gui_in_3d) · `viewport/gui_in_3d` · interface surface · [Web](https://godotengine.github.io/godot-demo-projects/viewport/gui_in_3d/)
- [Screen Capture](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/viewport/screen_capture) · `viewport/screen_capture` · screenshot capture · [Web](https://godotengine.github.io/godot-demo-projects/viewport/screen_capture/)
- [Split Screen Input](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/viewport/split_screen_input) · `viewport/split_screen_input` · local multiplayer controls · [Web](https://godotengine.github.io/godot-demo-projects/viewport/split_screen_input/)

## xr

- [Mobile VR Interface Demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/xr/mobile_vr_interface_demo) · `xr/mobile_vr_interface_demo` · mobile headset · Local
- [XR Binding Modifier demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/xr/openxr_binding_modifier_demo) · `xr/openxr_binding_modifier_demo` · controller actions · Local
- [XR Character Body Centric Movement demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/xr/openxr_character_centric_movement) · `xr/openxr_character_centric_movement` · locomotion character · Local
- [OpenXR compositor layer demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/xr/openxr_composition_layers) · `xr/openxr_composition_layers` · layers overlay · Local
- [XR Hand Tracking Demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/xr/openxr_hand_tracking_demo) · `xr/openxr_hand_tracking_demo` · hands gestures · Local
- [XR Origin Centric Movement demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/xr/openxr_origin_centric_movement) · `xr/openxr_origin_centric_movement` · locomotion origin · Local
- [OpenXR Passthrough Demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/xr/openxr_passthrough) · `xr/openxr_passthrough` · mixed reality · Local
- [OpenXR Render models demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/xr/openxr_render_models) · `xr/openxr_render_models` · device models · Local
- [XR spectator view demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/xr/openxr_spectator_view) · `xr/openxr_spectator_view` · spectator camera · Local
- [WebXR demo](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/xr/webxr) · `xr/webxr` · browser headset · [Web](https://godotengine.github.io/godot-demo-projects/xr/webxr/)
