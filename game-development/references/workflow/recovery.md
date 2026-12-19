# Keep a playable fallback

Protect the current working candidate and one immediately preceding verified build. A failed or untested candidate never displaces the last verified copy. Keep generated artifacts outside tracked source and shipping inputs unless the project already manages them there. Never reset a working tree, overwrite saves or delete owner files to rotate a snapshot.

- Before a risky change identify the tested revision, dependencies, toolchain, content version, platform, entry point, expected first action and backup path. Preserve uncommitted work separately. A commit alone cannot recover untracked assets.
- For large builds a pinned revision plus exact restore, build and launch commands is acceptable. Include required SDKs, assets and configuration names without secrets. Rehearse in a clean separate location with a disposable profile. Mark untested instructions unverified.
- Smoke-test cold entry, an intentional miss, retry and reopen. Once verified, promote the candidate and retain its verified predecessor. Only rotate managed copies after checking recovery. On the first build test a clean relaunch and record that no predecessor exists.
- For regressions run both builds with the same seed, input, settings and route. Isolate the earliest divergence and keep a known-good launch available during the fix. Respect save schema direction. Use a copied fixture for an old build.

At handoff update [Playable Builds](../../scripts/usage.md#playable-builds-and-quality) and progress.md. Include the last verified action, reproducible fault, fallback, next experiment and actual run result. Do not add a second handoff file.
