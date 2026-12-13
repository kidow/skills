# Pixel type

Record native cell size, baseline, glyph advance, intended game resolution and supported scales. Inspect bitmap filtering, atlas padding, edge bleed, pixel snapping and camera transforms together. Test a native grid and integer multiples before considering fractional scaling.

Keep UI placement stable while the world camera scrolls. Compare a slow pan, diagonal movement and animated counters at each supported resolution. Check cropped ascenders, inconsistent stroke widths and missing punctuation. Do not assume every script fits the same cell.

When the host forces fractional scaling or the player requests larger text, evaluate a separate UI layer or readable alternate face. Preserve layout, focus and hit areas. Verify the alternative at actual play size.
