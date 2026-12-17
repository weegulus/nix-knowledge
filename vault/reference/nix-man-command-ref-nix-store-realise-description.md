---
source: cairns/nix-man-command-ref-nix-store-realise-description.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-store-realise-description

> nix 2.35.6+jobserver (live) manual, command-ref/nix-store/realise.md: Description -- Each of *paths* is processed as follows: - If the path leads to a [store derivation]: 1.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/realise.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/realise.html

# Description


Each of *paths* is processed as follows:

- If the path leads to a [store derivation]:
  1. If it is not [valid], substitute the store derivation file itself.
  2. Realise its [output paths]:
    - Try to fetch from [substituters] the [store objects] associated with the output paths in the store derivation's [closure].
      - With [content-addressing derivations] (experimental):
        Determine the output paths to realise by querying content-addressed realisation entries in the [Nix database].
    - For any store paths that cannot be substituted, produce the required store objects:
      1. Realise all outputs of the derivation's dependencies
      2. Run the derivation's [`builder`](https://nix.dev/manual/nix/latest/language/derivations.html#attr-builder) executable
         <!-- TODO: Link to build process page #8888 -->
- Otherwise, and if the path is not already valid: Try to fetch the associated [store objects] in the path's [closure] from [substituters].

If no substitutes are available and no store derivation is given, realisation fails.

[store paths]: https://nix.dev/manual/nix/latest/store/store-path.html
[valid]: https://nix.dev/manual/nix/latest/glossary.html#gloss-validity
[store derivation]: https://nix.dev/manual/nix/latest/glossary.html#gloss-store-derivation
[output paths]: https://nix.dev/manual/nix/latest/glossary.html#gloss-output-path
[store objects]: https://nix.dev/manual/nix/latest/store/store-object.html
[closure]: https://nix.dev/manual/nix/latest/glossary.html#gloss-closure
[substituters]: https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-substituters
[content-addressing derivations]: https://nix.dev/manual/nix/latest/development/experimental-features.html#xp-feature-ca-derivations
[Nix database]: https://nix.dev/manual/nix/latest/glossary.html#gloss-nix-database

The resulting paths are printed on standard output.
For non-derivation arguments, the argument itself is printed.

{{#include ../status-build-failure.md}}

## Related cairns

- [[nix-reference]]
