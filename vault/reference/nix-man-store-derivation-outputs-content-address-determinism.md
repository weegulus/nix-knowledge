---
source: cairns/nix-man-store-derivation-outputs-content-address-determinism.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-derivation-outputs-content-address-determinism

> nix 2.35.6+jobserver (live) manual, store/derivation/outputs/content-address.md: Determinism -- In the earlier discussion of how self-references are handled when content-addressing store objects, it was pointed out that methods of producing store object...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/derivation/outputs/content-address.md`
url: https://nix.dev/manual/nix/latest/store/derivation/outputs/content-address.html

### Determinism

In the earlier [discussion of how self-references are handled when content-addressing store objects](https://nix.dev/manual/nix/latest/store/store-object/content-address.html#self-references), it was pointed out that methods of producing store objects ought to be deterministic regardless of the choice of provisional store path.
For store objects produced by manually inserting into the store to create a store object, the "method of production" is an informally concept --- formally, Nix has no idea where the store object came from, and content-addressing is crucial in order to ensure that the derivation is *intrinsically* tamper-proof.
But for store objects produced by derivation, the "method is quite formal" --- the whole point of derivations is to be a formal notion of building, after all.
In this case, we can elevate this informal property to a formal one.

A *deterministic* content-addressing derivation should produce outputs with the same content addresses:

1. Every time the builder is run

  This is because either the builder is completely sandboxed, or because all any remaining impurities that leak inside the build sandbox are ignored by the builder and do not influence its behavior.

2. Regardless of the choice of any provisional outputs paths

  Provisional store paths must be chosen for any output that has a self-reference.
  The choice of provisional store path can be thought of as an impurity, since it is an arbitrary choice.

  If provisional outputs paths are deterministically chosen, we are in the first branch of part (1).
  The builder the data it produces based on it in arbitrary ways, but this gets us closer to [input addressing].
  Deterministically choosing the provisional path may be considered "complete sandboxing" by removing an impurity, but this is unsatisfactory

  <!--

  TODO
  (Both these points will be expanded-upon below.)

  -->

  If provisional outputs paths are randomly chosen, we are in the second branch of part (1).
  The builder *must* not let the random input affect the final outputs it produces, and multiple builds may be performed and the compared in order to ensure that this is in fact the case.

## Related cairns

- [[nix-reference]]
