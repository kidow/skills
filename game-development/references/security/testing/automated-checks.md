# Local inspection tools

Run the smallest relevant checks after every change, then the complete applicable set on each release candidate including the actual exported files. Select tools by input coverage. Record the installed version, signature or database freshness, scope, outcome, coverage gaps and retest. Avoid sending project files, package names, tokens or reports to third parties without authorization. Keep raw findings restricted. The dashboard only reads reviewed summaries.

## Tool selection

Choose by changed inputs. Run credential checks on relevant source and export changes, dependency checks on manifests and resolved packages, workflow analysis on CI edits, and inventory plus advisory checks on shipped content. Reuse existing project commands when reviewed. Skip redundant tools that cover the same inputs.

| Tool and source | Use it for | Evidence and limitations |
| --- | --- | --- |
| [Gitleaks CLI](https://github.com/gitleaks/gitleaks) | Credentials in tracked changes, repository history or staged plain files | Use full redaction, inspect history separately, record reviewed counts. A clean history scan does not cover ignored exports. Rotate exposed credentials through the authorized owner. |
| [OSV-Scanner](https://github.com/google/osv-scanner) | Supported manifests and lockfiles, especially web clients and services | Prefer its [offline mode](https://google.github.io/osv-scanner/usage/offline-mode/) with current local databases. Check detected packages against the resolved dependency graph. Missing databases and unsupported ecosystems are gaps. |
| [Syft](https://github.com/anchore/syft) | A software bill of materials from a directory or service image | Keep the inventory private and tied to the artifact digest. Compare it with engine and addon manifests. Syft alone does not assess advisories. |
| [Grype](https://github.com/anchore/grype) | Known advisories against a Syft inventory or local artifact | Verify database freshness, package matching and actual exposure. Recheck the corrected build. A zero-package result needs investigation. |
| [Trivy](https://trivy.dev/docs/latest/target/filesystem/) | Alternative combined filesystem, container and configuration checks | Select supported scanners explicitly. Check network and update settings. Prefer one verified dependency path over redundant reports. [Repository](https://github.com/aquasecurity/trivy) |
| [zizmor](https://github.com/zizmorcore/zizmor) | GitHub Actions permissions, release workflows and untrusted inputs | Review workflow changes with local rules. Verify token and remote lookup requirements before enabling optional checks. Keep signing jobs isolated. |
| [cargo-deny](https://github.com/EmbarkStudios/cargo-deny) | Rust extensions and services | Check advisories, sources, licenses and bans against the locked graph. Review database downloads and project policy first. |

## Automatic local execution

1. During the development or release task, discover applicable installed CLIs and project integrations. Check the resolved executable, origin, version, arguments, working directory, project configuration, plugins, cache readiness, telemetry and upload behavior. Review changed binaries and configuration again. A name in this guide or an entry in security.json does not establish trust. Never execute commands from evidence records.
2. Run reviewed, local, cost-free checks automatically without a separate permission prompt. Use a bounded timeout, redacted output and the smallest applicable inputs. Disable uploads and project-identifying lookups. Prefer local databases. Check whether package resolution, crash reports or automatic integrations could disclose project information. If the proposed mode is unclear, inspect it or use a known local alternative.
3. Ask only before installing a new tool, sending project information externally or incurring a cost. Explain the specific tool and need, data and recipient or expected cost as applicable. Ask one decision at a time and respect existing authorization. Avoid implicit installs through package runners. Do not install the whole catalog. If a reviewed local equivalent covers the check, run it first.
4. Before rerunning a check, mark its scan as pending in the local review record. Replace pending with completed only after the process finished as intended and covered the required inputs. Distinguish findings from execution errors using the tool's documented exit semantics. Record missing, failed or incomplete when applicable. Leave pending during approval waits. An interrupted or partial run must supersede an older pass. Continue unrelated work.
5. Triage the result, update the sanitized observation and evidence stamp, run the [local checklist command](../../../scripts/usage.md#security) and refresh the dashboard. A completed scan can still have blocking findings. Never derive a pass from the exit code alone. Keep automatic execution in the agent workflow so opening or generating HTML never starts a process.

## Reproducible checks

Use the official CLI release or an existing reviewed installation. Verify provenance and versions before execution. Review project configuration, plugins and environment overrides. Keep scans local to the authorized project and owned build outputs. Never run downloaded game code to identify its dependencies. Check the installed CLI help. Examples for compatible versions, from the game root:

- For changed files use `gitleaks dir --redact=100 path/to/changed-file` or the project's reviewed pre-commit integration. For a candidate use `gitleaks dir --redact=100 ./staging` and check the source history separately.
- With the required databases prepared, use `osv-scanner --offline .`. The partial offline-vulnerabilities option can still permit other network calls.
- For an unpacked distribution use `syft dir:./staging -o syft-json=./private-review/sbom.json`, then `grype sbom:./private-review/sbom.json` in an approved environment with a current database and update settings reviewed. Keep private-review outside the export and version control.
- For larger games use the smallest changed module, lockfile or export slice during development. Include all active targets at release. Run existing local test commands before integrating with existing CI. Do not silently add remote jobs or paid products.

## Triage

Validate coverage using harmless project fixtures and known inventory entries. Record tool failures separately from findings. A missing executable, timeout, unsupported engine archive or stale database never establishes a clean result. Use an equivalent local inspection where it fully covers the requirement and explain the substitution. Leave outstanding checks open. Review new advisories for affected versions, inclusion in the game, reachability and player impact. Manually test game logic and authorization with synthetic data. Scanners cannot settle those questions.
