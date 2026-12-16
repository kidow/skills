# Known issues and player recovery

Start from the [existing defect record](../quality/release.md). Keep one stable issue ID. Show the symptom in player language, affected versions and platforms, reproduction conditions, status, safe workaround and the build that verified a fix. Omit internal notes, identities, raw logs and unverified third-party commands.

| Symptom | First checks | Recovery boundary |
|---|---|---|
| Missing input | Active context, focus, device assignment, OS layout and remapping layers | Offer device-specific reset with a cancel path |
| Black screen | Last display change, output and refresh support | Use a tested fallback or reversible display reset |
| Missing progress | Store, profile, save path and sync state | Preserve both copies before resolution. Never instruct blind deletion |
| Startup failure | Build, runtime requirements and known incompatibilities | Offer only verified steps and a redacted support route |

Reproduce in a disposable environment. Record whether steps were tested and how to undo them. Until verified, label the workaround unavailable. After a fix retest the affected build path and an upgrade, update the issue and reconcile the [guide](../publishing/player-guide.md). Follow [reporting and consent](operations.md) before collecting diagnostics.
