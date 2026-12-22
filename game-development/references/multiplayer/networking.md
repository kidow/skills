# Select transport and traffic policy

Start with the [authority decision](architecture.md), platform support and the action that feels worst under delay. Prefer the existing engine transport when it meets the need.

## Trace the path

Record how a guest discovers a session, obtains permission, reaches the endpoint, negotiates a compatible build and becomes ready. Test direct reachability and the supported fallback on independent connections. Separate a room being listed from a successful game connection. [Valve's Steam Datagram Relay](https://partner.steamgames.com/doc/features/multiplayer/steamdatagramrelay) illustrates relayed connectivity for peers and servers. Check actual availability for each target platform.

## Map information to delivery guarantees

| Traffic | Typical policy | Recovery |
| --- | --- | --- |
| Ready state, inventory, match outcome | Reliable messages with revisions and operation IDs | Reconcile against the authoritative snapshot after reconnect |
| Frequent pose updates | Sequence and discard obsolete samples when the transport allows | Refresh the pose if a baseline is missing |
| Movement input | Number by simulation step, acknowledge processed steps | Resend a bounded history or apply the agreed missing-input rule |
| Voice or cosmetic cues | Limit queue age and rate independently | Discard expired cues and preserve critical text or ping equivalents |

Use independent channels where available so a large optional message cannot stall a gameplay commit. [Godot's channel guide](https://docs.godotengine.org/en/stable/tutorials/networking/high_level_multiplayer.html) demonstrates this separation. With a single ordered stream, cap payload size and collapse unsent superseded updates before queuing. Reliable delivery alone cannot prevent duplicate awards across retries.

## Measure

Log the path actually chosen, connection time, RTT, variation in delay, loss, queue age, bytes per direction and simulation step duration. Compare the same room at minimum and maximum supported population with and without optional traffic. Repeat with a burst of joins, a stalled receiver and recovery. Compare against the project's response budget using [matched network measurements](../optimization/networking.md).
