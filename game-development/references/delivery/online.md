# Deliver a reliable shared game or service

Use this guide for online dependencies, including asynchronous saves, shared progression and matchmaking. Start from [service boundaries](../backend/services.md). A managed platform service may cover the requirement. Compare operating effort, data ownership, availability, cost, portability and recovery before proposing another server. Ask before provisioning or incurring costs.

## Establish authority and failure behavior

For each operation record the initiating participant, trusted decision maker, allowed inputs, version, durable result, acknowledgement, timeout and player-visible recovery. Specify how guest progress, linked accounts and multiple devices interact. Preserve conflicting saves until the player or an approved rule resolves them.

| Workload | Decision to document | Failure rehearsal |
| --- | --- | --- |
| Asynchronous progression | Owner of save revisions, offline changes and merge policy | Two devices update one revision and reconnect in reverse order |
| Turn-based session | Owner of turn number, timer, legal action and result | A delayed move arrives after the next turn begins |
| Real-time co-op | Host or dedicated authority, reconnect snapshot and host departure policy | A host leaves between checkpoint and settlement |
| Competitive or rewarded play | Trusted result validation, eligibility and durable grant | A client resubmits a settled match or claims a conflicting score |

## Design the session when players share a simulation

1. Specify lobby, join, ready, active, suspended, reconnecting, settled and closed transitions. Define capacity, matchmaking fallback, region selection, accessibility of decline and cancel, timeouts, late join and abandonment. Resolve pause and backgrounding for the participants who remain.
2. Choose simulation and replication rates from measured responsiveness, bandwidth and target load. Keep render time separate. For real-time input send sequence and simulation step. Acknowledge accepted input, restore the authoritative state after a correction and replay only pending local inputs. Interpolate remote states where appropriate. For turn-based play use ordered actions and revision checks instead.
3. Record what a returning player receives in a snapshot, which later events replay and when a reconnect reservation expires. Test loss of authority. Use host migration only if ownership transfer is explicitly supported. Otherwise terminate safely and preserve earned progress by policy.
4. Rehearse settlement with a stable operation ID. Validate eligibility, record the outcome and grant in one durable operation or use a reconciled ledger. Drop the reply after commit. Retry with the same ID and verify that every client sees the same final reward exactly once. Reject a conflicting payload for an existing ID.

## Keep the service operable

- Version the protocol, content, save schema and minimum supported client. Test old client with new service and new client with old service where rollout permits. Add compatible data first, migrate in recoverable batches, verify reads and delay removals until old clients and rollback obligations expire. For incompatible versions show a safe update route before accepting writes.
- Isolate development, private testing and live data. Use test identities and synthetic records for rehearsals. Limit operator tools by role. Preview the affected records before any approved correction and record the reason, actor, scope and verification. Separate investigations from privileged writes. Include reporting, blocking, moderation and appeal paths for player communication.
- Model peak load from observed arrivals and session length. For example, 2 joins per second sustained over 600-second sessions gives roughly 1,200 concurrent players in steady state. At 4 players per full match that is 300 matches before accounting for empty seats, lobbies and reserve capacity. Estimate actions per second, bytes per player, storage growth and budget at both ordinary and burst load.
- In an authorized isolated environment ramp to planned load, sustain it, simulate a reconnect burst and drain. Measure queue depth, tail response time, tick overruns, failed writes and recovery. Set stop limits before the test. Degrade optional features first and give waiting players a timeout and safe exit. Record the actual tested ceiling separately from estimates.
- Define the longest acceptable outage (RTO) and maximum tolerable loss of recent data (RPO) for each critical store. Restore a backup into isolation, replay permitted changes and compare a sample of identities, entitlements, progress and totals. Measure time to resumed service and age of the newest recovered transaction. Reconcile missing or duplicate writes before reopening.

Run [independent client tests](../testing/multiplayer.md) where applicable. Keep a compact trace of versions, link conditions, input order, observed correction, final state, recovery time and open gaps. Link the [incident procedure](live-ops.md) and [shutdown plan](preservation.md) to the same dependencies.
