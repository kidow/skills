# Incremental — Reinvestment and growth rates

Use this when spending accumulated resources changes how quickly the next resources arrive. Clicking and offline income are optional. Show how each purchase changes the time to the next goal and the choices that follow.

## First prototype

Start with manual collection, a generator, a multiplier, and an automation unlock. Show the projected output and wait for buying another generator versus saving for the multiplier.

## Design decisions

With base price b, growth factor r, and k generators owned, the next costs b·r^k. For r > 1, n more cost b·r^k·(r^n−1)/(r−1). For r = 1, use b·n. If each item rounds individually, use that same rounding in previews and checkout instead of rounding the sum.

## Verification

At base 10, factor 2, and zero owned, three cost 70. Balances of 69, 70, and 71 should buy at most 2, 3, and 3. Spending 60 to raise output from 5 to 8 per second pays back in 20 seconds. Compare that with waiting for an unlock due in 10 seconds.

For prestige resets, preview losses and permanent bonuses. Compare time to the same goal before and after resetting, time to a new decision, and longest wait without a purchase. Test duplicate resets from one save, overflow, precision loss, and bulk versus repeated purchases.

Reference example from [Kongregate on generator prices and bulk purchases](https://www.kongregate.com/en/pages/the-math-of-idle-games-part-i).
