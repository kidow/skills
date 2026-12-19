# Reproduce a build outside the editor

Start with the [engine probe](../engines/index.md). Repeat the export as soon as the slice includes input, one imported asset and persistent state. Keep a working local command or an exact editor recipe in the project before adapting it to [existing CI](../testing/ci.md).

## Freeze the inputs

1. Record the source revision and any local changes, exact engine and modules, SDK and host, lockfiles, asset import settings, startup scene, build target, architecture and configuration. Include content bundles and service configuration by version. Keep signing material and account secrets outside the project.
2. Define where a development build, private release candidate and public package read saves and service endpoints. Prevent test writes to live accounts. Verify the release configuration removes debug controls, test currency, verbose logs, mock purchases and development endpoints.
3. Use a fresh output directory for each target. Pin the inputs needed to recreate it from a clean checkout. Resolve real tool paths and inspect project tasks before using the examples below. Substitute only verified project values.

## Pick the matching recipe

### Godot

Pin the editor and matching export templates. Save the main scene and a named release preset. Check the selected resources include files loaded by name, fonts, translations and imported data. Keep export credentials private. With the output directory created and the destination including its file name, adapt the [Godot command line](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html) to the pinned version.

```sh
"$GODOT" --headless --path "$PROJECT" --export-release "$PRESET" "$OUTPUT_FILE"
```

Inspect import and export diagnostics. Move the complete output, including any separate resource pack, to a clean location. Start without access to the project tree and load a level through the normal transition. Check case-sensitive paths and writable user data.

### Unity

Match the project editor version, target module, package lock and scripting backend. Select the target profile, startup scenes, graphics API, build number and code stripping settings. Build dependent content catalogs before the player. Check that a fresh install can resolve the intended catalog with an empty cache.

For automation use an existing static editor build method or implement one that selects the agreed settings, calls the player build, checks the result and exits with failure on errors. Verify the [editor arguments](https://docs.unity3d.com/6000.0/Documentation/Manual/EditorCommandLineArguments.html) for the installed version. The method below is a project variable, never a built-in task.

```sh
"$UNITY" -batchmode -quit -projectPath "$PROJECT" -buildTarget "$TARGET" -executeMethod "$BUILD_METHOD" -logFile "$BUILD_LOG"
```

Check for editor-only dependencies, missing shaders and stripped code on the target. If the result is a native project, finish its platform build and signing before testing the installable package.

### Unreal Engine

Set the game default map, packaged maps and dynamically referenced assets. Choose the target, configuration, prerequisites and staging directory. Use a Project Launcher profile to build, cook, stage and package. Review the generated [Automation Tool command](https://dev.epicgames.com/documentation/en-us/unreal-engine/build-operations-cooking-packaging-deploying-and-running-projects-in-unreal-engine) and preserve the verified `BuildCookRun` arguments in the local recipe. Strip any deploy or run steps outside the approved environment.

Run the staged package with no editor or source assets. Travel from the startup map to a streamed area. Check a soft reference, shader readiness, save location and required runtime libraries. Build a separate server target only when the network design calls for it.

### Browser engines

Pin the runtime and use the project's locked install and production build scripts. For an unbundled Canvas game stage only the required entry point and resources. For PlayCanvas include dependencies from the selected export. For Phaser and PixiJS check atlas, font and audio paths. For Three.js include model buffers, textures, workers and decoders used at runtime.

Serve the staged output locally under the planned path and [hosting configuration](../publishing/web.md). Test a cold cache, interrupted asset load and refresh from an older cached version. Confirm that HTML and versioned resources stay compatible and save data survives the update. Check touch, keyboard focus, sound unlock and the intended browser/device combination.

## Promote a tested artifact

| Step | Check before advancing |
| --- | --- |
| Local reproduction | A clean checkout produces the intended package. A deliberately failed test in an isolated fixture returns failure. |
| Existing CI | Run the same tasks on a matching runner. Key caches by toolchain, target and locked inputs. Prove one cold build. Keep privileged signing away from untrusted jobs. |
| Package | Record build ID, archive digest, byte size, bundled content versions and restricted locations for symbols and logs. Verify the signature where applicable. Check for accidental secrets or debug files. |
| Installed candidate | Verify the package on each required device. Capture first launch, playable input, save, quit and resume, plus a supported upgrade. Repeat the [release checks](../testing/release.md) per candidate. |
| Handoff | Retain the current artifact and one previous verified build or a reproducible revision and command for oversized builds. Map any store-generated package to the uploaded build and test the delivered variant. |

Stop promotion on an unexpected artifact, missing evidence or a mismatch between the approved and staged versions. Preserve the failing log and last known working recipe. Rebuilding after approval creates a new candidate even when the version label is unchanged.
