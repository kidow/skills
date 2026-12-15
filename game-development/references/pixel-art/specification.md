# Measurable pixel art direction

Extend the [art direction](art-direction.md) record once per approved style revision. Inherit common rules and describe exceptions by family. Measure existing samples before proposing numbers. Show conflicting samples to the owner before selecting a baseline. Keep the four initial directions and combined motion review in the [existing approval](index.md).

| Decision | Example for one side-view game | How to verify |
|---|---|---|
| Logical view | 320 × 180, 16 px tiles, fixed play area | Match visible bounds on every aspect ratio |
| Actor | 32 × 32 cell, 26 px standing silhouette, pivot (16, 29) from top left | Overlay the contact pose on a ground line |
| Ink and light | 1 px outer contour, top-left key, three cloth values | Compare lit edges across facings and tile seams |
| Color | Versioned swatches by role, binary actor alpha, translucent fog on a separate layer | Check clean sources separately from composites |
| Motion | Four-frame row, holds of 100, 80, 100, 80 ms | Check contact, loop seam and measured travel |
| Presentation | Integer fit, nearest sampling, bars, separate readable UI | Check [rendering](rendering.md) and [type](../typography/pixel-fonts.md) |

Use [the sample profile](sample-profile.json) only as an example for this four-frame actor sheet. Replace its colors with the approved complete list for the family. Cell dimensions include transparent margins. Columns and rows describe an untrimmed regular sheet. Block size is the exact exported enlargement of one logical pixel, normally 1 for native files. Use distinct profiles for different export scales. Reference the profile from the existing record and [check it](validation.md) after each export. Do not derive the acceptance palette from the image under test.
