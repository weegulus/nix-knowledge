---
source: cairns/nix-man-protocols-derivation-aterm-use-for-encoding-to-store-object.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-protocols-derivation-aterm-use-for-encoding-to-store-object

> nix 2.35.6+jobserver (live) manual, protocols/derivation-aterm.md: Use for encoding to store object -- When derivation is encoded to a [store object] we make the following choices: - The store path name is the derivation name with `.drv` suffixed at the end In...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/protocols/derivation-aterm.md`
url: https://nix.dev/manual/nix/latest/protocols/derivation-aterm.html

## Use for encoding to store object

When derivation is encoded to a [store object] we make the following choices:

- The store path [name](https://nix.dev/manual/nix/latest/store/store-path.html#name) is the derivation name with `.drv` suffixed at the end

  Indeed, the ATerm format above does *not* contain the name of the derivation, on the assumption that a store path will also be provided out-of-band.

- The derivation is content-addressed using the ["Text" method] of content-addressing derivations

Currently we always encode derivations to store object using the ATerm format (and the previous two choices),
but we reserve the option to encode new sorts of derivations differently in the future.

[store derivation]: https://nix.dev/manual/nix/latest/glossary.html#gloss-store-derivation
[store object]: https://nix.dev/manual/nix/latest/glossary.html#gloss-store-object
["Text" method]: https://nix.dev/manual/nix/latest/store/store-object/content-address.html#method-text

## Related cairns

- [[nix-reference]]
