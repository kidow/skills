# Extraction shooter — Returning safely and handling loss

Create a choice between exploring further and returning now. Track stored, brought-in, newly acquired, and successfully extracted items separately.

## First prototype

Offer two exits with different travel times and an optional reward. Preview what survives success or failure before departure and again before extraction.

## Design decisions

Resolve timeout versus extraction, ownership when only part of the group returns, and disconnect grace periods. Settle each run ID once.

## Verification

Test a shutdown just before extraction, a reconnect in progress, storage overflow, and consecutive empty runs. Measure first-return success and how often players lack resources to start again.

Reference example from [ARC Raiders on extraction rates and adjustments](https://arcraiders.com/news/pve-returns-as-map-condition).
