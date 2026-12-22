# Compare multiplayer operating costs

Follow the project [cost comparison](../templates/records.md). Start with local tests, then compare player hosting, platform relay and managed or dedicated options that support the player promise. Obtain explicit approval before spending or provisioning. A free allowance may expire, apply only to some regions or exclude traffic charges.

## Estimate demand by region and time bucket

- Concurrent players in matches are approximately the player arrival rate multiplied by mean session duration under steady demand. Keep lobby population and spectator connections separate. Use a measured peak or launch scenario for bursts.
- Estimate active rooms by rounding concurrent in-match players divided by mean occupied seats upward. Cross-check with measured room arrivals and lifetime. Include partially filled rooms and reservations.
- For dedicated hosting add ready room capacity, divide by measured safe rooms per instance and round upward. Calculate instance-hours per time bucket, including idle minimums and provider billing granularity.
- For bandwidth multiply measured billable bytes per second by active time, then convert to the provider's units. Use either aggregate server measurements or per-recipient measurements with recipient counts. Check relay billing separately for inbound and outbound traffic. Account for voice, joins, retransmissions and downloads once.

Example with assumed inputs for one region — 180 in-match players at three per room need 60 active rooms. Six reserve rooms and eight rooms per instance require nine instances. Over two steady hours the estimate is 18 instance-hours. At 10,000 outbound bytes per second per player during those hours the game sends 12.96 decimal GB before any additional traffic.

## Compare scenarios

Present normal, peak and reconnect-burst ranges. Separate one-time setup, recurring minimums and metered charges. Include matchmaking, persistence, logs, moderation and operator time where applicable. Record currency, region, dated rate source, excluded fees and the first scaling threshold. [Amazon GameLift Servers pricing](https://aws.amazon.com/gamelift/servers/pricing/) illustrates compute and traffic inputs. Verify actual rates on the chosen provider's site before quoting. Keep estimates distinct from measured usage and invoices.
