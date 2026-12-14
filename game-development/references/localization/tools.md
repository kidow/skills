# Choose translation tools by workflow

Start with project files and version control. Preserve a single authoritative catalog. Test a small export, edit, import and rollback before migrating. Confirm maintenance, supported formats, license, data exposure and operating costs. Ask before incurring costs or sending private scripts to another service.

| Need | Candidate | Adoption check |
|---|---|---|
| Individual offline editing | [OmegaT](https://omegat.org/) for glossary and memory suggestions | Preserve keys, context, markup and approved variants through the actual file filter |
| Repeatable structural checks | [Translate Toolkit pofilter](https://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/pofilter_tests.html) | Select relevant tag, variable and format checks. Inject one known defect and verify it is caught. Inspect false positives. |
| Shared review | [Weblate screenshots](https://docs.weblate.org/en/latest/admin/translating.html), [workflows](https://docs.weblate.org/en/latest/workflows.html) and [memory](https://docs.weblate.org/en/latest/admin/memory.html) | Test permissions, reviewer separation, Git conflicts, memory visibility, backups and private source access |

Add infrastructure only when it solves an observed coordination problem. Keep the [engine integration](engine-integration.md) independent of the review service. None of these tools certifies narrative correctness.
