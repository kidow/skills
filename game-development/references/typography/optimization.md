# Font budgets

Measure download and install size, startup, first appearance, CPU layout cost, atlas memory, batch changes and frame spikes on representative devices. Compare like scenes and label cold and warm captures. Use [performance checks](../testing/performance.md).

For a fixed vocabulary compare a prebuilt atlas against runtime generation. For large scripts and user text test dynamic growth, eviction, repeated fallback and a full atlas. Estimate uncompressed base memory as width × height × bytes per pixel × page count. Verify actual allocation including padding and mipmaps in the profiler.

Where rights allow, subset only a known corpus. Include punctuation, formatted values, dynamic names and required shaping data. Keep a tested path for unpredictable input. Avoid baking every font size by default. Check visual quality at minimum and maximum scale before accepting savings.

Replay rapid counter changes and first visits to text-heavy screens. Verify no stale measurements, blank frames or missing glyphs after scene changes. Recheck rights and [coverage](localization.md) after conversion.
