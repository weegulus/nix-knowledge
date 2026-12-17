---
source: cairns/nix-man-store-building-what-derivations-can-be-built.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-building-what-derivations-can-be-built

> nix 2.35.6+jobserver (live) manual, store/building.md: What derivations can be built -- Actually only some derivations are ready to be built.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/building.md`
url: https://nix.dev/manual/nix/latest/store/building.html

## What derivations can be built

Actually only some derivations are ready to be built.
In particular, only [*resolved*](./resolution.md) derivations can be built.
That is to say, a derivation that depends on other derivations is not ready yet to be built, because some of those other derivations might not have yet been built.
If the other derivations are indeed all built, we can witness this fact by resolving the derivation, and converting all the derivation's input references into plain store paths.

> **Note**
>
> Note that [input-addressing](derivation/outputs/input-address.md) derivations are improperly resolved.
> As discussed on the linked page, the current input-addressing algorithm does not respect resolution-equivalence of derivations (\\(\\sim_\mathrm{Drv}\\)).
> That means that if Nix properly resolved an input-addressed derivation, the resolved derivation would have different input addresses, violating expectations.
> Nix therefore improperly resolves the derivation, keeping its original input-addressed output paths, creating an invalid derivation that is both resolved and instructed to create the outputs at the originally expected paths.

## Related cairns

- [[nix-reference]]
