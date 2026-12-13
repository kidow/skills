# Loading and service interruptions

Identify the destination, blocking work and whether cancellation is safe. Show determinate progress only for measurable work. Use a status message otherwise. Preserve the previous playable state until the destination is ready.

Define timeout, retry, cancel and offline routes per operation. A required update needs a way to retry after returning. Show maintenance status without promising a reopening time that is unknown.

Test slow storage, denied downloads, resume after suspension and a late first response after retry. Ensure abandoned requests cannot change screens or grant duplicate rewards.
