# Implement shared text styles

Inventory the target engine version, supported file formats, shaping, fallback behavior and licensing constraints. Map [role keys](hierarchy.md) to shared resources. Keep text separate from artwork for changing values. Resolve exact weights and fallback order without relying on a developer's installed fonts.

- Unity: inspect the active UI stack. For TextMesh Pro check font assets, atlas population, material presets and fallback chains. For UI Toolkit verify shared styles and panel scaling.
- Godot: use project themes and role overrides. Check inherited font settings, fallback, filtering and stretch behavior.
- Unreal: use shared text styles and composite fonts where appropriate. Check script ranges, localization and cooked assets.
- Browser: declare authorized files and weights. Wait for required faces before measuring or caching canvas text. On load failure use an explicit fallback and remeasure. For bitmap engines verify glyph metrics and atlas coordinates.

Use the [engine routes](../engines/index.md) for the selected runtime. Verify font loading in a clean exported build, including offline support where promised. Test a missing primary file. Report fallback use instead of accepting a silent mismatch.
