# UI, layout and text

## Isolate

Record invalidations, layout passes, glyph creation, row recycling and overdraw during rapid updates.

## Test one intervention

Update changed values only. Separate static and changing regions. Virtualize long lists with stable selection IDs. Cache text measurements with font, locale, width and scale keys.

## Verify

Check focus after recycling, long translations, live balances, rapid input and [font atlas growth](../typography/optimization.md). Never display stale prices or eligibility. Compare [matched runs](regression.md) and report tradeoffs.
