# Where to find fonts for a game

Start each new game with the [catalog and live search procedure](catalog/index.md). Search beyond listed families and compare current alternatives with the relevant catalog entries. Preserve source URLs, verification dates and selection reasons.

Extend [comparable game research](../screens/research.md) with typography evidence. Look across close peers, target devices, reading tasks and supported scripts. Record the edition, screen, task, source, date and observed behavior. Separate a confirmed font credit from a visual guess. Do not extract game files. Recheck current terms at the source.

## Source both free and commercial options

- [Fontworks game cases](https://fontworks.co.jp/case/game/) lists shipped titles and families. Compare the single listed face for Suika Game with the range listed for Persona 5 Tactica. Verify roles from screen evidence before assigning them.
- Browse [Google Fonts](https://fonts.google.com/) by script, then check the exact release and its license. For Korean pixel art inspect [Galmuri](https://github.com/quiple/galmuri) and [NeoDunggeunmo embedding instructions](https://neodgm.dalgona.dev/embedding_fonts.html). The latter requests copyright and full license notices with the game. Consult the [OFL FAQ](https://openfontlicense.org/ofl-faq/) for covered files.
- For Korean commercial faces ask the foundry about runtime distribution. [Hangulssi](https://hangulssi.com/index.php/license/) distinguishes design uses and embedding. For other markets compare [Monotype game licensing](https://www.monotype.com/resources/expertise/understanding-game-licensing-monotype) and [Type Network app licensing](https://typenetwork.com/support/licensing/app). Check title, style, platform, term and distribution limits for the actual offer.
- [Adobe Fonts licensing](https://helpx.adobe.com/fonts/using/font-licensing.html) illustrates why access in a design application does not establish runtime embedding rights.

Record the verified source and allowed preview method for each candidate. Compare the actual project cost for required weights, seats, targets, updates, ports, downloadable content and renewal. Include currency, date and source. Mark missing pricing as quote required. Do not count an unpriced offer as free. Follow [rights review](licensing.md) and [selection](selection.md).

## AI experiments only on explicit request

Keep generation outside the default shortlist. Review current code, checkpoint, dependencies, reference authorization and output terms before use. Do not train on a commercial font merely because it can be embedded. Evaluate experiments separately from the four existing-font options.

- [FontGPT v2.6](https://huggingface.co/tenzer0/fontgpt-v2.6) takes reference letters from a TTF or OTF file and can export SVG outlines and an experimental TTF. Printable ASCII from ! through ~ only. No automatic kerning or hinting. The card reports mean shape IoU around 0.55 on unseen fonts. This is not a readability score.
- [Korean VQ-Font](https://huggingface.co/HERIUN/vqfont-korean-handwriting) produces individual 128 × 128 Hangul images from a small reference set. Its model card reports image similarity on held-out fonts and flags unclear upstream licensing. It does not supply a complete generated typeface.
- [FontDiffuser](https://github.com/yeungchenwa/FontDiffuser) produces glyph images. The repository limits use to non-commercial research without additional permission. Keep it outside commercial production unless cleared.

A [separate Hangul study](https://www.mdpi.com/2079-9292/15/23/5742) measures machine recognition and explicitly leaves human reading untested. Do not compare scores across different tasks. Inspect contours, character identity, advance widths, pairs, punctuation and actual human reading. Keep generated lettering distinct from a usable UI font.
