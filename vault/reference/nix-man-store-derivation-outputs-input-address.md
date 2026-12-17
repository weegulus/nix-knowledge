---
source: cairns/nix-man-store-derivation-outputs-input-address.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-derivation-outputs-input-address

> nix 2.35.6+jobserver (live) manual, store/derivation/outputs/input-address.md: Input-addressing derivation outputs -- [input addressing]: #input-addressing "Input addressing" means the address the store object by the *way it was made* rather than *what it is*.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/derivation/outputs/input-address.md`
url: https://nix.dev/manual/nix/latest/store/derivation/outputs/input-address.html

# Input-addressing derivation outputs

[input addressing]: #input-addressing

"Input addressing" means the address the store object by the *way it was made* rather than *what it is*.
That is to say, an input-addressed output's store path is a function not of the output itself, but of the derivation that produced it.
Even if two store paths have the same contents, if they are produced in different ways, and one is input-addressed, then they will have different store paths, and thus guaranteed to not be the same store object.

## Related cairns

- [[nix-reference]]
