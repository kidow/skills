# Game programming patterns

Read [selection](selection.md) and the single pattern tied to the current problem. Use the [genre matrix](genre-matrix.md) to narrow a search, [failure modes](anti-patterns.md) during review and [validation](validation.md) for regression coverage. Keep the [Architecture record](../../../scripts/usage.md#architecture) about actual systems. Do not require a pattern inventory of rejected ideas.

These are original application notes informed by Robert Nystrom's [Game Programming Patterns](https://gameprogrammingpatterns.com/contents.html). His [architecture chapter](https://gameprogrammingpatterns.com/architecture-performance-and-games.html) explains the cost of premature flexibility. In [Event Queue](https://gameprogrammingpatterns.com/event-queue.html) he describes overlapping sound playback on *Henry Hatsworth in the Puzzling Adventure*. For a swarm game, test whether merging simultaneous impact sounds preserves warning cues without merging hits.

## Design

| Choice | Signal |
| --- | --- |
| [Command](design/command.md) | Player, AI and replay should issue the same action. A tactics game needs undo without reverse-engineering every input device. |
| [Flyweight](design/flyweight.md) | Thousands of forests or repeated enemy skins duplicate texture and material data. |
| [Observer](design/observer.md) | One confirmed outcome should update unrelated consumers such as a quest, badge and HUD. |
| [Prototype](design/prototype.md) | New waves spawn a configured enemy with a specific equipment and behavior setup. |
| [Singleton](design/singleton.md) | One platform session or device must have a unique owner. Global access can conceal dependencies between tests or sessions. |
| [State](design/state.md) | Contradictory flags allow dashing while stunned or reviving after death. A boss needs explicit phases. |

## Sequencing

| Choice | Signal |
| --- | --- |
| [Double Buffer](sequencing/double-buffer.md) | Simultaneous tactics or a cellular simulation changes its answer when iteration order changes. |
| [Game Loop](sequencing/game-loop.md) | Movement, cooldowns or replay change with refresh rate, stalls or pause. |
| [Update Method](sequencing/update-method.md) | Many enemies or projectiles need to advance independently without blocking a frame. |

## Behavioral

| Choice | Signal |
| --- | --- |
| [Bytecode](behavioral/bytecode.md) | Designers need many combinations of spell effects with bounded, repeatable execution. |
| [Subclass Sandbox](behavioral/subclass-sandbox.md) | Character powers repeat setup and cleanup while each ability needs a different sequence of game actions. |
| [Type Object](behavioral/type-object.md) | A growing enemy or equipment catalog creates a subclass for every small stat variation. |

## Decoupling

| Choice | Signal |
| --- | --- |
| [Component](decoupling/component.md) | Enemies, traps and props share damage or movement behavior but have different combinations. |
| [Event Queue](decoupling/event-queue.md) | An explosion emits many sound requests or delayed notifications must cross update phases. |
| [Service Locator](decoupling/service-locator.md) | Optional platform services or audio backends need a replaceable implementation across a legacy codebase. |

## Optimization

| Choice | Signal |
| --- | --- |
| [Data Locality](optimization/data-locality.md) | A measured hot loop spends too much time traversing scattered actor data. |
| [Dirty Flag](optimization/dirty-flag.md) | Repeated changes trigger expensive inventory, path or transform recalculation before anyone reads the result. |
| [Object Pool](optimization/object-pool.md) | Profiling shows stalls from repeatedly creating and releasing short-lived effects or projectiles. |
| [Spatial Partition](optimization/spatial-partition.md) | Many nearby-target or collision queries make full scans expensive. |

The [upstream license](https://github.com/munificent/game-programming-patterns/blob/master/LICENSE) assigns CC BY-NC-ND 4.0 to the listed text and style file types, including HTML and Markdown, and MIT to other files, including C++ sources. Link to chapters. Write independent examples. Check the actual source file and retain required notices for reused code.
