# Declare scale and constraints

Extend the existing family record with the decisions needed to reproduce the asset. Inspect an existing known-good export in the engine first.

- Identify the gameplay role, closest and typical viewing distance, camera projection, target platform and expected number of visible copies. Distinguish a distant facade, interactive exterior and traversable interior. Resolve uncertain playable space before modeling it.
- Record source and engine units, up and forward axes, pivot, snap interval, attachment names and collider ownership. Import a known-length marker and a player proxy once to verify the convention. Apply axis conversion in one place.
- Match silhouette proportions, edge softness, minimum readable detail, material roles, texel density and lighting to the approved sample. Name fixed landmarks and permitted variation.
- Derive triangle, material slot, texture memory, bone, influence and LOD targets where applicable from [approved performance goals](../optimization/performance-budget.md) and a measured representative scene. Leave unmeasured targets provisional.
- Keep stable IDs linking editable sources, procedural parameters, reference rights, Blender file, bake recipe, exporter version, target path and evidence. Keep previews out of the runtime package.

Example: an exterior inn on a one-metre kit grid uses a front threshold pivot, a two-metre scale marker and separate door hinge. Match the actual player collider and navigation clearances before repeating the module. Do not infer interior scope from lit windows.
