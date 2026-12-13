# Local and continuous checks

Start with a repeatable local command for each selected suite. Reuse the project's task runner. Document working directory, prerequisites, versions, fixture reset, nonzero failure status and output locations. Run the command locally and verify a known failing fixture is detected in isolation.

Connect those commands to existing CI when available. Confirm with the owner before adding an external service or incurring new cost. Keep local coverage when CI is absent. Use separate disposable profiles per job, bounded timeouts and least-privilege credentials. Exclude private saves, secrets and personal recordings from artifacts.

Run fast rule and integration checks on applicable changes. Put expensive device, endurance or simulation jobs on suitable existing runners at milestones. Retain the failing seed, trace and relevant artifacts. Report skipped jobs separately. A green headless run does not verify real-device play. Keep publishing separate from testing.
