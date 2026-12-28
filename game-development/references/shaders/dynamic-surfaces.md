# Dynamic surfaces

Start with [baked states](../3d-art/materials/weathering.md). For meaningful immediate feedback compare a shader blending fixed maps with updating a small field at runtime. Use a matched scene at peak overlap. Record precision, resident memory, update radius, texture upload cost and frame time on the minimum target. Prefer the simpler path meeting the observed need. Use the [shader production record](../../scripts/usage.md#shader-lab) for shader evidence and the [material record](../../scripts/usage.md#materials) for the state captures.

1. Define the trigger, coordinate frame, radius, strength, lifetime, recovery and cancellation. Separate cosmetic marks from rule-bearing state. Never derive authority from a client-only pixel.
2. For local changes keep a bounded field. Invalidate touched cells plus a filter border, cap work per frame and inspect seams when crossing tiles. Use a known initial state and stable event ordering. Reproduce two simultaneous events, a boundary hit, a pause and a reload.
3. For shared clues verify visibility for each role, late join and reconnect. Preserve equivalent clues when disabling costly shading. Ask before changing mechanics or fairness.
4. For a critical system link [Algorithms](../algorithms/index.md) to real game exports showing inputs, resulting state, edge cases and measurements. A cosmetic blend needs no invented algorithm entry.
5. A custom engine effect uses engine captures. Preserve [Shader Lab](index.md) review and opt-in WebGL controls. Never run imported WGSL or procedural scripts on dashboard refresh. Check rights and owner approval before adopting external code.
