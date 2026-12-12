# Idle — Automation and returning to play

Distinguish work that continues unattended from decisions that require a return. If automation runs only while the game is open, make that limit explicit.

## First prototype

Build one generator with limited storage. On return, show elapsed time, credited time, actual earnings, what stopped production, and the next decision.

## Design decisions

Clamp elapsed time between zero and the offline cap. Split the calculation where boosts expire or inputs run out. Save the balance and settlement timestamp together.

## Verification

At two units per minute with empty storage for 50 and a 30-minute cap, a 40-minute absence earns 50. Explain that storage filled after 25 minutes. Test clock rollback, sleep, forced exit, and two consecutive resumes. Compare expected and actual earnings over equal online and offline periods.

Reference example from [Playing to Wait, a taxonomy of idle games](https://research.monash.edu/en/publications/playing-to-wait-a-taxonomy-of-idle-games/).
