# Script coverage and fallback

Follow the project's language scope. For a single language test that language and any required names, symbols and input only. Introduce multilingual work when additional languages enter scope. Follow [language settings](../settings/language.md) for switching.

Extract actual strings and dynamic patterns. Add punctuation, controller labels, currency, negative values, user names and allowed chat input. Compare required characters with the shipped font data and inspect rendered words. A character map cannot prove shaping or correct fallback.

When relevant check Hangul syllables and mixed Latin baselines, CJK punctuation and breaks, combining marks, contextual joining, bidirectional numbers and mirrored controls. Identify which file actually rendered each missing run. Align fallback weight, line metrics and optical size.

Test overflow at the narrowest supported width and largest text setting. Never silently drop unsupported player input. Exercise cold start, missing font, late load and language change if available. Recheck the packaged build without locally installed development fonts.
