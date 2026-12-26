# Game UI Database and screen review

Start with the [Game UI Database](https://www.gameuidatabase.com/) and the [UI research process](references.md) for new directions and material changes. Sample close peers, an adjacent genre and accessible examples where useful. Search by player task and screen type, then input, HUD elements, visual treatment and color. Compare equivalent states. Never scrape, mirror, bypass access controls or automate collection. If blocked, record that gap and switch to Interface In Game, official screenshots, manuals and timestamped gameplay. Never count inaccessible pages as observations.

## From example to decision

- Compare entry, default focus, selection, error, cancellation and return. Note device, input, edition, screen state and date. Inspect hierarchy, density, typography, icon meaning, edge clearance and playfield obstruction.
- Watch uncut input through feedback, interruption and recovery. Record the timestamp and visible cues. Cite developer accounts for intent where available. Label inferred behavior. A still cannot prove timing or input handling.
- Explain which principle to adopt or reject and why it suits this game. Preserve original layouts and artwork. Reuse the existing four-layout and font approvals. Keep a single evidence log in [ui-review.json](../../scripts/usage.md#ui-references-and-ui-inspector).
- Default to public page links and notes. Only include a local external preview with documented use and display rights. The generated HTML contains any permitted previews. Keep it private unless redistribution is also authorized.

## Inspect the actual game

Select representative screens covering the critical player journey and shared UI components. Include risk states such as long translations, controller focus loss, low health overlays or destructive confirmations. Reuse unchanged evidence. Add or revisit only affected screens and newly risky states. Use a stable screen ID and one record per distinct capture. Skip only games with no applicable interface and record why.

1. Capture the actual build at target resolution. Compare before and after at the same camera, state and scale. Check layout, type, grid and safe insets against the approved Design System and platform guidance. Check real notches and asymmetric margins in engine.
2. Drag the ruler to measure source pixels. Mark HUD rectangles and compare their combined area against the project's playfield needs. Check actual targets and reticles behind them. Rectangle coverage is an estimate, not an opacity mask.
3. Sample foreground and adjacent background in Original mode. Check dynamic worst cases. Use grayscale and approximate color vision modes to find confusing signals. Confirm redundant shapes, labels and cues with gameplay and accessibility testing. A sampled ratio alone does not certify readability.
4. Inspect multiple widths for legibility. Test actual engine reflow, cropping and focus at each supported aspect ratio, input device and locale. Capture separate variants when risky. Exercise motion, cancel, interruption and return with the real controls.
5. Record measurements, observed results and evidence. Fix deviations or document the approved exception in the linked design rule. Dashboard tools are transient and never approve a screen or write back measurements automatically.
