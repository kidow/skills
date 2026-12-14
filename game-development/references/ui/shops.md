# Shops and transaction feedback

Connect offers to [economy rules](../systems/economy.md). Separate buying, selling, trading and buyback. Show the current mode, balance and currency near the final action. Keep real-money flows under the separate [monetization policy](../systems/monetization.md).

## Quote before commit

Display item identity, owned count, bundle size, unit price, quantity, fees, discount order, total, remaining balance, stock and destination capacity. Distinguish temporary availability from permanent ownership. For equipment include a [comparison](inventory.md). Explain the limiting rule for a disabled action.

Example: 40 tokens, 7 per item, 2 tokens per order and space for three. The affordable count is five but the maximum purchasable count is three. Preview 23 spent and 17 remaining. For nonlinear pricing compute each quote from the actual rules.

Use an explicit review for costly or irreversible actions. Revalidate price, balance, stock and capacity at commit. If the price changes, show the new quote for acceptance. Bind the action to one transaction ID. While pending, prevent duplicate submission. Reconcile unknown outcomes before retry. A successful receipt must correspond to the persisted balance and inventory even if the screen closes.

Test zero and maximum quantity, insufficient balance, full bag, sold-out offer, stale quote, last item sold concurrently, duplicate confirmation, disconnect after debit and relaunch. Show how to recover from partial or pending states without claiming an unconfirmed reward.
