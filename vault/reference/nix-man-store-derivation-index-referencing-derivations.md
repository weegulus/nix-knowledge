---
source: cairns/nix-man-store-derivation-index-referencing-derivations.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-derivation-index-referencing-derivations

> nix 2.35.6+jobserver (live) manual, store/derivation/index.md: Referencing derivations -- Derivations are always referred to by the [store path] of the store object they are encoded to.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/derivation/index.md`
url: https://nix.dev/manual/nix/latest/store/derivation/index.html#derivation-path

### Referencing derivations {#derivation-path}

Derivations are always referred to by the [store path] of the store object they are encoded to.
See the [encoding section](#derivation-encoding) for more details on how this encoding works, and thus what exactly what store path we would end up with for a given derivation.

The store path of the store object which encodes a derivation is often called a *derivation path* for brevity.

## Related cairns

- [[nix-reference]]
