# Operate the selected topology

Start with [service boundaries](../backend/services.md) and record only services the selected modes actually need. Compare a local process, an existing platform service and a managed or self-operated alternative using the [same demand and cost assumptions](costs.md). Follow [online delivery](../delivery/online.md) before provisioning.

## Rehearse one life cycle

1. Mark the host ready only after the correct map, dependency versions and network listener are available. Distinguish a process being alive from a room accepting players.
2. Reserve a unique session, bind admitted identities to available seats and release abandoned reservations after a timeout. Retry placement with the same request identity. Simulate a guest leaving during allocation.
3. Record region, build, active rooms, occupied seats, admission failures, tick overruns and ready capacity. Monitor the oldest waiting party alongside averages. Set the response to full capacity, including a cancellable wait or an explicitly accepted alternate region.
4. Drain by closing admission, completing active matches, persisting settlements and releasing resources. Check an update while old and new versions coexist. Keep incompatible clients apart.
5. For player hosting, rehearse loss of the host. If transfer is supported, elect one successor, advance the session generation, restore a known checkpoint and reject old writes. Otherwise close the session with an explained progress outcome and offer regrouping.

## Size the reserve

Measure how many rooms one instance supports before latency, CPU, memory or bandwidth fails the project budget. Compare room arrivals during startup with the reserve of ready rooms. [Agones fleet autoscaling](https://agones.dev/site/docs/reference/fleetautoscaler/) is an example of reserving idle capacity for allocation. Test a burst beyond that reserve in isolation and confirm safe queuing. Follow the existing [load and recovery drills](../delivery/online.md) for launch and the [shutdown plan](../delivery/preservation.md) for retirement.
