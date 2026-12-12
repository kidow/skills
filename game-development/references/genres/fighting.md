# Fighting — Frame timing and input resolution

Define startup, active, and recovery intervals in simulation ticks. Align state transitions, input buffering, and cancellation windows on one timeline.

## First prototype

Build a practice view with two characters and a distance indicator. Replay one action on contact, block, and miss. Show when each character can act again.

## Design decisions

Define simultaneous input priority, directional interpretation after a side switch, and buffer lifetime during freeze effects. Separate animation speed from the simulation clock.

## Verification

Enter the same command just before, at both ends of, and just after the valid interval. Swap sides and vary display frame rate. Identify the first divergent replay tick.

Reference example from [Infil glossary on recovery](https://glossary.infil.net/?t=Recovery).
