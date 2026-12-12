# Resource sources, sinks, and rewards

For each resource, calculate opening balance + gains − spending = closing balance over a representative session. Include caps and rounding. Test zero balance, full storage, and repeated purchases.

- **Reward curves** — [OpenTTD · GetTransportedGoodsIncome](https://github.com/OpenTTD/OpenTTD/blob/master/src/economy.cpp) connects cargo quantity, distance, and delivery time to income. Hold quantity and distance fixed and vary delivery time around each penalty threshold. Then compare net profit per minute across short and long routes to detect a dominant strategy.
