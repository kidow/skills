# Diagnose recurring architecture failures

| Symptom | Inspect first | Smallest repair to try |
| --- | --- | --- |
| Restart grants two rewards | Competing writers, old subscriptions, delayed work | Keep one writer, disconnect and invalidate old work |
| Double jump after a stun | Contradictory flags or old input | Use explicit transitions and test denied edges |
| A UI listener changes combat results | Order-dependent events | Commit rules before notification and isolate presentation |
| Global manager owns every feature | Persistent mutable state with no clear lifetime | Move one value into its run owner and inject a narrow dependency |
| Two systems initialize each other | Direct cyclic calls or a hidden service lookup | Extract a shared data contract or coordinate from the parent |
| Every item needs a new subclass | Configuration mixed with behavior | Create typed definitions and retain code for unique behavior |
| A pool drops a projectile | Shared cosmetic and authoritative capacity | Separate budgets and test exhaustion |
| Reused assets carry old state | Shared definition mutated by an instance | Split definitions and live values, check reset |
| A refactor adds mostly wrappers | Hypothetical future flexibility | Preserve the simplest tested boundary and remove redundant layers |

Use concrete files and test cases. Distinguish a structural dependency cycle from a legitimate state loop or a bounded message exchange. Do not break real relationships merely to make a diagram look clean.
