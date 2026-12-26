# Layer contract

Separate planning geometry, ground, decoration, occluders, foreground and gameplay. Keep collision, navigation, spawn, event, portal, camera, sound and light semantics independent of decorative choices. Document offsets, visibility, opacity, grouping, parallax and engine sorting. Exclude authoring guides from play deliberately.

Export aligned transparent raster passes with one origin and extent. Use a flattened background plus individual diagnostic overlays. Draw navigation and collision from actual runtime shapes. For 3D use orthographic plans by floor with a recorded transform and height band. Project world markers into the same pixels. Never approximate arbitrary polygons as authoritative rectangles. Use a raster overlay for precise outlines.
