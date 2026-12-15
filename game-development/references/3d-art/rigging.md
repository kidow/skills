# Rigging and skinning

Identify the target skeleton, coordinate convention, rest pose, root, attachment sockets and engine influence limits. Check existing clips before changing bone names or hierarchy. Duplicate the master before editing a shared rig.

- For a hinged prop start with a pivot and a named child transform. Add bones only when the target workflow needs them.
- For a character place joints against anatomy in front and side views. Give elbows and knees a consistent bend direction. Fit control and deform rigs separately. Check left and right naming and local axes before mirroring.
- Normalize weights and locate unweighted vertices. Check the export influence limit after pruning. Inspect shoulder reach, twisting forearms, squats, fingers, garment intersections and facial extremes as relevant. Compare the silhouette with the approved model.
- Preserve controls in the authoring file. Bake required constraints to an export copy. Export the expected hierarchy, bind pose, sockets and shape keys. Reimport and compare bone count, transforms and a known pose before [clip testing](animation.md).

Optional reference: [character rigging](https://github.com/EL4CTEO/blender-skills/tree/ab56338e2c785a959d99fbaf31424e3dbae301fd/skills/blender-character-rigging).
