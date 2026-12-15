# Optional stacked sprites

Use for a rotating prop or small building when authored facings are impractical. Compare against a simple directional sprite at play size before expanding scope.

1. Align front, side and top silhouettes on a shared footprint and vertical axis. Resolve ambiguous hidden surfaces by hand. Preserve the source and label inferred geometry.
2. Draw horizontal slices from base to roof using a common center and canvas. Record elevation per slice, transparent holes, palette and pivot. Keep collision tied to the footprint.
3. Rotate all slices around the same pivot at each chosen angle. Draw low to high with a consistent upward offset. Precompute discrete facings if runtime sampling creates unstable edges. Recheck lighting when rotating painted highlights.
4. Compare cardinal and intermediate angles during a full turn. Check gaps, pivot drift, rear occlusion, ground contact and memory or draw cost with several visible instances. Fall back to fewer angles or authored views if the effect harms readability or frame time.

Include the result in the existing [composite approval](index.md). A separate 3D pipeline is unnecessary for this technique.
