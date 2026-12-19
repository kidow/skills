# Service boundaries

Use [online delivery](../delivery/online.md) to verify shared operations and recovery. Document [shutdown and player access](../delivery/preservation.md) before making service commitments.

Only add a service for a concrete requirement. Specify which data is local, shared, authoritative or recoverable. For each request record identity, allowed operation, schema version, idempotency key, timeout, retry limits, error UX and reconciliation source. Keep privileged credentials outside clients and logs.

Walk through guest creation, account linking, conflicting cloud saves, sign-out and deletion. Make destructive merges explicit. In [shared sessions](../systems/multiplayer.md), distinguish simulation time from arrival time and define what is restored after reconnect. For communities assign reporting, blocking, moderation and appeal workflows.

Estimate concurrency from arrivals per second times mean session seconds, and request rate from active users times actions per second. Check burst scenarios in an isolated authorized environment. Test duplicate, reordered and delayed events, temporary outage, stale clients and backup restoration. Maintain compatibility through a mixed-version rollout and rehearse disabling new fields before removing old ones.
