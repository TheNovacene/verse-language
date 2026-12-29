# Glyphonics symbol library

**Status: experimental, versions 0.1 and 0.2.** No parser, verse or enforcement system reads this yet.

- `symbols.v0.1.json` holds 54 symbols, each with a stable identifier, a default meaning and a drawing. Gryphons also have a minimum response.
- `symbols.v0.2.json` preserves the original 54 and adds the experimental Companion glyphon (55 symbols). Its drawing is in `extensions/` so the earlier manifest and drawing set remain intact. The receiving protocol remains pinned to 0.1.
- `receiving.v0.1.json` proposes how a system should receive a symbol, with checks. Not ready for live use.
- `svg/` holds the drawings.

The `functions` block says what a reader may and must not conclude from each kind of symbol. Match symbols by `id`, never by `character`.

A change to a meaning, a response or an identifier needs a new version file. Do not edit a released version in place.

The explanation is on the [documentation site](https://thenovacene.github.io/verse-language/glyphonics.html). Licence: CC BY-NC-SA 4.0, with no commercial use.
