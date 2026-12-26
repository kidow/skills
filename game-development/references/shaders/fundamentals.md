# Fragment fundamentals

Choose object UVs for attached detail, world coordinates for continuous terrain and screen pixels for overlays. Declare origin, units, aspect correction and texture wrap. Test a UV gradient and flat color before adding noise. Guard zero denominators and normalize only nonzero vectors.

Drive animation from a deliberate clock. Test pause, slow motion, long sessions and scene resets. Keep seed, time and camera fixed for comparisons. Check linear versus display color, straight versus premultiplied alpha, filtering and transparent ordering over both bright and dark backgrounds.

Expose only bounded artist controls. Preserve named settings in source control. Check minimum and maximum inputs, precision on the weakest target and repeatability after reload.
