---
source: cairns/nix-man-language-derivations.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-derivations

> nix 2.35.6+jobserver (live) manual, language/derivations.md: Derivations -- The most important built-in function is `derivation`, which is used to describe a single store-layer [store derivation].

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/derivations.md`
url: https://nix.dev/manual/nix/latest/language/derivations.html

# Derivations

The most important built-in function is `derivation`, which is used to describe a single store-layer [store derivation].
Consult the [store chapter](https://nix.dev/manual/nix/latest/store/derivation/index.html) for what a store derivation is;
this section just concerns how to create one from the Nix language.

This builtin function takes as input an attribute set, the attributes of which specify the inputs to the process.
It outputs an attribute set, and produces a [store derivation] as a side effect of evaluation.

[store derivation]: https://nix.dev/manual/nix/latest/glossary.html#gloss-store-derivation

## Related cairns

- [[nix-reference]]
