---
source: cairns/nix-man-store-derivation-outputs-content-address.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-derivation-outputs-content-address

> nix 2.35.6+jobserver (live) manual, store/derivation/outputs/content-address.md: Content-addressing derivation outputs -- The content-addressing of an output only depends on that store object itself, not any other information external (such has how it was made, when it was made,...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/derivation/outputs/content-address.md`
url: https://nix.dev/manual/nix/latest/store/derivation/outputs/content-address.html

# Content-addressing derivation outputs

The content-addressing of an output only depends on that store object itself, not any other information external (such has how it was made, when it was made, etc.).
As a consequence, a store object will be content-addressed the same way regardless of whether it was manually inserted into the store, outputted by some derivation, or outputted by a some other derivation.

The output spec for a content-addressed output must contains the following field:

- *method*: how the data of the store object is digested into a content address

The possible choices of *method* are described in the [section on content-addressing store objects](https://nix.dev/manual/nix/latest/store/store-object/content-address.html).
Given the method, the output's name (computed from the derivation name and output spec mapping as described above), and the data of the store object, the output's store path will be computed as described in that section.

## Related cairns

- [[nix-reference]]
