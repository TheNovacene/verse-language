# Glyphonics symbol library

**Status: experimental, versions 0.1, 0.2, 0.3 and 0.4.** No parser, verse or enforcement system reads this yet.

- `symbols.v0.1.json` holds 54 symbols, each with a stable identifier, a default meaning and a drawing. Gryphons also have a minimum response.
- `symbols.v0.2.json` preserves the original 54 and adds the experimental Companion glyphon (55 symbols). Its drawing is in `extensions/` so the earlier manifest and drawing set remain intact. The receiving protocol remains pinned to 0.1.
- `symbols.v0.3.json` preserves all 55 definitions from 0.2 and adds Unpledged (56 symbols). Its drawing is also in `extensions/`.
- `symbols.v0.4.json` preserves all 56 definitions from 0.3 and adds Heard (57 symbols). Its drawing is in `extensions/`.
- `receiving.v0.1.json` proposes how a system should receive a symbol, with checks. Not ready for live use.
- `svg/` holds the drawings.

The `functions` block says what a reader may and must not conclude from each kind of symbol. Match symbols by `id`, never by `character`.

A change to a meaning, a response or an identifier needs a new version file. Do not edit a released version in place.

The explanation is on the [documentation site](https://thenovacene.github.io/verse-language/glyphonics.html). Licence: CC BY-NC-SA 4.0, with no commercial use.
