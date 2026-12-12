# Persistence, upgrades and recovery

Identify durable profile state, current run, settings, unlocks, offline timestamp and transient presentation. Test the chosen storage backend in its real origin or application container. File URLs, private browsing, hosted origins and embedded webviews may not share storage. If persistence is unavailable, tell the player and offer session-only play or export when appropriate.

Version each record. Capture a consistent snapshot at a defined boundary with a monotonic revision. Validate required fields, stable content IDs and finite ranges. Write a new slot or use an atomic transaction. Verify before changing the active pointer. Keep the last valid copy. Couple balance changes to claim IDs and settlement time.

Migrate copies one schema at a time. Map renamed IDs, supply documented defaults and reconcile removed content. Reject unsupported newer records without overwriting them. For cloud conflicts preserve both branches until the merge policy or player resolves them. Do not sum two independently spent balances.

Test fresh, historical, malformed, full-storage, interrupted and future-version fixtures. Save immediately before a story branch, claim or generated room. Reload twice and compare resources, available actions, quests, seed and next event. Rehearse downgrade with a copy before rollback.
