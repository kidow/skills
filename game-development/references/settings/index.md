# Settings selection and verification

Use [real game examples](../screens/research.md) before recommending categories or defaults. Reuse the screen research and fill gaps for the target device.

Start from the [screen inventory](../screens/index.md). Pick options based on player needs, host capabilities and implemented systems. Load a guide only when relevant. Use [persistence](persistence.md) for any saved or reversible change. An inline mute button can satisfy a small game's entire audio menu.

## Rendering and presentation

- [Display and safe recovery](display.md)
- [Rendering quality](graphics.md)
- [Camera and motion](camera.md)
- [HUD and interface](interface.md)

## Player experience

- [Audio preferences](audio.md)
- [Input and remapping](controls.md)
- [Rules and convenience](gameplay.md)
- [Access and assistance](accessibility.md)
- [Language and localization](language.md)

## Connected features

- [Online and communication preferences](network.md)
- [Privacy, account and data](privacy.md)

## Select by target

- Embedded web puzzle: consider mute, instructions, input, legibility and motion. Omit native monitor controls and unsupported rendering tiers.
- Mobile game: consider touch layout, safe areas, haptics, battery and performance, suspension and permission recovery. Use system controls when the host owns the setting.
- Desktop 3D campaign: evaluate output recovery, quality presets, camera comfort, bindings, controller switching, mix and assistance. Distinguish settings available from the title from those requiring live gameplay.
- Shared games: add only supported online controls. Review privacy even for offline games if diagnostics or accounts transmit data.

## Option record

Use one row per independent behavior in the existing project record. Group identical behavior but list the keys. Record why a category is excluded. Resolve unknown defaults by testing target hardware or asking for a product decision.

| Key and availability | Values and initial source | Apply and recovery | Storage | Status and acceptance |
|---|---|---|---|---|
| audio.music, music bus present | 0–100, approved mix | Preview, cancel restores prior level | Profile in this example | Planned. Verify mute survives relaunch and effects remain audible |

For each included option verify entry, meaningful change, recovery and effective behavior after relaunch when persistent. Capture device, build and result. A control without a working effect remains unfinished. Check that changing a preset leaves unrelated preferences intact.
