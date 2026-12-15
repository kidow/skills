# Sharp output and camera motion

Use the [engine test scene](engine-integration.md). Record logical size, actual drawable buffer size and displayed size separately. For integer fit take the floor of the smaller width and height ratios. Center the result and assign any odd spare pixel to one side. At 320 × 180, 720p fits 4× and 1080p fits 6×. A buffer smaller than the logical view needs an explicit compact layout or downsampling decision.

1. Draw world layers to a shared logical target and upscale once with nearest sampling. Preserve the approved framing. Expanding the view can reveal hidden areas or change competitive visibility. Check browser zoom, display density and resizing. Keep separately scaled text within safe bounds.
2. Keep simulation and collision precise. For strict motion round the final object-minus-camera displacement once. Derive parallax from absolute camera positions. Avoid rounding physics, accumulating rounded deltas or snapping parent and child separately.
3. For smoother pans, render a padded world with an integer camera origin. Shift the enlarged image by the negative residual camera fraction multiplied by the integer scale and rounded to display pixels. At 4× a camera at 10.25 draws from 10 and shifts left one display pixel. Clip the padding and leave HUD fixed. Never apply both camera corrections. Test seams at negative positions and direction reversals.
4. Prefer authored poses for rotation, squash and stretch. For approved runtime transforms compare the smallest diagonals and outlines frame by frame. Reject uneven blocks and accidental smoothing. Test slow pursuit, teleport and one full layer wrap at different frame rates.

If a defect appears only during a pan, freeze animation, disable effects and compare logical and displayed captures before editing assets.
