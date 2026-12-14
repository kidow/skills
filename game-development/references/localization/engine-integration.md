# Text pipeline and import verification

Keep IDs stable through language changes and independent of saves. Preserve source fallback and report unexpected fallback explicitly. Keep translator notes, private story facts and test-only comments out of shipped catalogs.

- [Godot gettext](https://docs.godotengine.org/en/4.6/tutorials/i18n/localization_using_gettext.html): use message context to disambiguate repeated words and translator comments to explain constraints. Verify extraction and plural selection with the installed version.
- [Unity Localization CSV](https://docs.unity3d.com/Packages/com.unity.localization@1.5/manual/CSV.html): test a comment-preserving export and reimport with shared and locale-specific notes. Match package version before automating.
- Other pipelines: retain the existing format and stable IDs. When metadata cannot round-trip, keep a keyed sidecar and detect orphaned entries.

Round-trip a small fixture with quotes, line breaks, markup, repeated source text under distinct meanings, named arguments and quantity variations. Validate argument names and types with the actual formatter. Allow legitimate reordering and locale-specific plural categories. Avoid composing sentences from fragments. Test zero, one, two and applicable regional cases with actual numbers, dates, currencies and player names.

Use [pseudolocalization](https://docs.godotengine.org/en/stable/tutorials/i18n/internationalizing_games.html) for expansion and missing extraction. Follow [font checks](../typography/localization.md) for real scripts, layout direction and fallback. Pseudo text cannot demonstrate a correct translation. Verify the packaged build without development fonts.
