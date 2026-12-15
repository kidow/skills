# Recover a generated grid

Work on a copy. Keep the original canvas bounds, pivot and crop offset. Recovery estimates the source grid. It cannot infer the intended art from arbitrary painted detail.

1. Inspect several opaque regions at high nearest magnification. Accumulate strong horizontal and vertical color or alpha transitions separately. Ignore margins and repeated empty runs. Compare likely periods and offsets against small features as well as long edges. A broad flat run may span many cells.
2. Overlay candidate lines on the face, outer boundary and ground contact. For example, edges at x = 2, 6, 10 and y = 1, 5, 9 suggest a 4 px pitch at (2, 1). Test other patches before accepting. Preserve fractional boundaries until sampling. Never discard a partial edge containing art.
3. If patches disagree, the axes are stretched or outlines split across cells, try a corrected crop or regenerate with a simpler pose. With no stable lattice, redraw at target scale. Do not force arbitrary detail through a tiny resize.
4. For a stable grid, sample one logical pixel per cell. Determine coverage from alpha first. For binary art use majority coverage and inspect thin features and ties manually. Select a dominant visible color, map by [material ramp](palette.md) and restore intentional one-pixel gaps. Ignore hidden RGB. Preserve approved soft alpha separately.
5. Compare the recovered dimensions to the approved cell. Restore padding and pivot, then compare frames on a fixed ground line. Never independently fit each pose to its bounding box. Reject missing features or flickering outlines even if the [numeric checks](validation.md) pass.

Optional reference: [unfake.js](https://github.com/jenissimo/unfake.js) for grid estimation. Review a pinned version before use. Test a known enlarged sprite with asymmetric padding and compare recovered logical pixels to the original. No external tool is required.
