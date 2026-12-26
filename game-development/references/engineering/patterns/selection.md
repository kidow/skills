# Select a pattern from an observed change

1. Read the actual input handler, rule owner, state writer, consumers and tests. Trace one player action, including what must be rejected, what happens after retry and which values persist. Establish the smallest reproducible failure or the next committed feature.
2. First try a function, a data record, an enum or an existing engine service. Identify which change would otherwise touch unrelated code. Read only the matching [pattern](index.md). Combine patterns only when each solves a separate problem.
3. Capture current outcomes and relevant costs. Migrate a single vertical path behind the same boundary. Compare under identical inputs, then remove the superseded route. Keep a reversible checkpoint. Never allow two owners to award the same result.
4. The agent may test and apply behavior-preserving internal changes. Before changing save compatibility, multiplayer authority, a core rule or introducing cost, explain the impact and ask one decision at a time. Follow existing permissions for external dependencies or publication. Record decisions with the affected system.
5. Maintain [Architecture](../../../scripts/usage.md#architecture) from implementation and tests. Record the selected approach, a concrete reason and why a simpler option falls short. Plain code is a valid outcome. Do not require a design-pattern vote or a catalog review each time.

## Engine fit

Check the installed version and actual execution order. Nystrom's examples explain design with C++. Translate the behavior into the target engine's idioms.

- Godot — [Scene organization](https://docs.godotengine.org/en/stable/tutorials/best_practices/scene_organization.html), [signals](https://docs.godotengine.org/en/stable/getting_started/step_by_step/signals.html) and [processing](https://docs.godotengine.org/en/stable/tutorials/scripting/idle_and_physics_processing.html). Investigate the [official demos](../../engines/godot-demo-workflow.md) when appropriate.
- Unity — Verify [execution order](https://docs.unity3d.com/6000.0/Documentation/Manual/ExecutionOrder.html) in the project's version. Keep reusable definitions separate from per-session state.
- Web — [requestAnimationFrame](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame) timestamps drive presentation. [dispatchEvent](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/dispatchEvent) dispatches synchronously. Explicitly model deferred work and background tabs.
