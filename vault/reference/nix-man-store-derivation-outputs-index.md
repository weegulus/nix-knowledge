---
source: cairns/nix-man-store-derivation-outputs-index.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-derivation-outputs-index

> nix 2.35.6+jobserver (live) manual, store/derivation/outputs/index.md: Derivation Outputs and Types of Derivations -- As stated on the main pages on derivations, a derivation produces store objects, which are known as the *outputs* of the derivation.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/derivation/outputs/index.md`
url: https://nix.dev/manual/nix/latest/store/derivation/outputs/index.html

# Derivation Outputs and Types of Derivations

As stated on the [main pages on derivations](../index.md#store-derivation),
a derivation produces [store objects](https://nix.dev/manual/nix/latest/store/store-object.html), which are known as the *outputs* of the derivation.
Indeed, the entire point of derivations is to produce these outputs, and to reliably and reproducibly produce these derivations each time the derivation is run.

One of the parts of a derivation is its *outputs specification*, which specifies certain information about the outputs the derivation produces when run.
The outputs specification is a map, from names to specifications for individual outputs.

## Related cairns

- [[nix-reference]]
