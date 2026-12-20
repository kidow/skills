# Find the uncertainty that can change the plan

Write each material dependency as a falsifiable claim. Include the consequence of being wrong and the smallest test that would change the next investment. [Alistair Doulin's Prototyping Tips](https://www.gamedeveloper.com/business/prototyping-tips) recommends testing the elements that could make or break the game early.

## Check the risk from several angles

- **Experience** — Would the intended choice still matter after the first success? Try a repeat under a changed constraint.
- **Feasibility** — Would target latency, input, networking, export, save size or frame budget invalidate the idea? Test the limiting device or use a bounded spike. Record remaining hardware gaps.
- **Production** — Can the team reproduce the target quality within its constraints? Measure another comparable unit when scaling [content](production-readiness.md).
- **Delivery** — Could platform rules, content rights, operating cost or external lead time block the chosen release? Check the actual dependency before building around it. Keep external actions and expenses separately authorized.

## Rate only what matters

High impact means failure would change the core promise, target, scope or critical path. Low impact means a local change would recover. High uncertainty means little representative evidence or conflicting observations. Low uncertainty means the relevant behavior has already been demonstrated under comparable conditions. Use the project's current evidence. Avoid numerical odds without data.

| Impact | Uncertainty | Default action |
| --- | --- | --- |
| High | High | Test the smallest decisive case first |
| High | Low | Schedule the known dependency before it blocks integration |
| Low | High | Park it with a reason and revisit trigger |
| Low | Low | Batch routine work when it becomes relevant |

A necessary prerequisite inherits the urgency of the test it enables. A leaderboard is usually deferrable for a local puzzle and may be the main risk for a competitive score challenge. Decide save compatibility early if it shapes the architecture. Defer a full save browser until it matters. Reassess after the first observation using [priority selection](priority-selection.md).
