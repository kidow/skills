# Frame time, memory, and runtime behavior

Use the [optimization directory](../optimization/index.md) for budgets, engine-specific profiling, subsystem changes and regression evidence.

Set budgets on a named device. Capture a busy scene and repeated scene reloads. Compare frame-time spikes, memory growth, and loading before and after one change.

- **Frame stalls and timers** — [GDevelop · TimeManager.update](https://github.com/4ian/GDevelop/blob/master/GDJS/Runtime/timemanager.ts) caps elapsed time before applying the time scale. Inject a long frame during a cooldown, then pause and resume. Specify which timers follow simulation time and which follow wall time. Verify that the HUD and action availability agree.
