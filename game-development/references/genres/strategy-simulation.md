# Strategy simulation — Production and expansion

Create an opportunity cost between expanding current output and investing in new options. Specify when commands commit in turn-based or real-time play.

## First prototype

Start with three workers and two resources. Compare time to a common goal when adding workers first versus unlocking technology first.

## Design decisions

Define when queues charge costs, cancellation refunds, population limits, and worker reassignment. For long waits, specify return notifications and how queued orders stay valid.

## Verification

Test simultaneous completions exceeding a cap, depleted resources, and loss of production facilities. Identify when early differences become irreversible.

Reference example from [Age of Empires IV on worker allocation](https://www.ageofempires.com/news/age-of-empires-iv-tips-to-help-you-get-started/).
