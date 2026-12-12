# MMORPG — Shared worlds and persistence

Separate personal quests, party progress, and world events. Define participation credit and what survives late arrival or departure.

## First prototype

Build one town and a public event. Two players at different quest stages join. After one reconnects, both should understand their own progress and the shared outcome.

## Design decisions

Tie each event instance to per-account reward records. Track creation, removal, and circulation of tradable rewards separately. Plan a low-population alternative and a participation limit for crowded events.

## Verification

Test simultaneous claims, disconnects during zone transfer, and leaving just before completion. Reconcile both balances and fees across a trade. Observe time to a new player's first collaboration.

Reference example from [EVE Online on currency sources and sinks](https://www.eveonline.com/news/view/monthly-economic-report-may-2026).
