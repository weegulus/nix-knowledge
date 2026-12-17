---
source: cairns/nix-man-store-derivation-outputs-content-address-purity.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-derivation-outputs-content-address-purity

> nix 2.35.6+jobserver (live) manual, store/derivation/outputs/content-address.md: Purity -- Because the derivation output is not fixed (just like with [input addressing]), the [builder] is not given any impure capabilities [^purity].

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/derivation/outputs/content-address.md`
url: https://nix.dev/manual/nix/latest/store/derivation/outputs/content-address.html

### Purity

Because the derivation output is not fixed (just like with [input addressing]), the [builder] is not given any impure capabilities [^purity].

> **Configuration note**
>
> Strictly speaking, the extent to which sandboxing and deprivilaging is possible varies with the environment Nix is running in.
> Nix's configuration settings indicate what level of sandboxing is required or enabled.
> Builds of derivations will fail if they request an absence of sandboxing which is not allowed.
> Builds of derivations will also fail if the level of sandboxing specified in the configure exceeds what is possible in the given environment.
>
> (The "environment", in this case, consists of attributes such as the Operating System Nix runs atop, along with the operating-system-specific privileges that Nix has been granted.
> Because of how conventional operating systems like macos, Linux, etc. work, granting builders *fewer* privileges may ironically require that Nix be run with *more* privileges.)

That said, derivations producing floating content-addressed outputs may declare their builders as impure (like the builders of derivations producing fixed outputs).
This is provisionally supported as part of the [`impure-derivations`][xp-feature-impure-derivations] experimental feature.

## Related cairns

- [[nix-reference]]
