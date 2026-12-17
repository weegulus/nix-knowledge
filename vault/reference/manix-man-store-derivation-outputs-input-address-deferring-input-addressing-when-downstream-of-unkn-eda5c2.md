---
source: cairns/manix-man-store-derivation-outputs-input-address-deferring-input-addressing-when-downstream-of-unkn-eda5c2.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-store-derivation-outputs-input-address-deferring-input-addressing-when-downstream-of-unkn-eda5c2

> manix 2.37.0pre-5cc4538 manual, store/derivation/outputs/input-address.md: Deferring input-addressing when downstream of unknown CA store objects -- As the previous note says, the algorithm is *stuck* when an input is a floating content-addressed output that has not been built yet: there is no content add...

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/store/derivation/outputs/input-address.md`

### Deferring input-addressing when downstream of unknown CA store objects {#deferred}

As the previous note says, the algorithm is *stuck* when an input is a [floating content-addressed](./content-address.md#floating) output that has not been built yet: there is no content address to substitute for it, so the input masking cannot be completed and no input address can be computed.

The derivation is still written to the store, with its outputs *deferred*: an output in this state has no store path at all, and the environment variable named after it is empty.
This costs nothing, because a derivation's own store path is [content-addressed](https://nix.dev/manual/nix/latest/store/store-object/content-address.html#method-text) on the bytes of its serialization, which do not depend on its output paths being known.

A deferred output does not use a third kind of addressing alongside input- and content-addressing.
It is input-addressed; it just does not know its path yet.

Being stuck is contagious.
A derivation with deferred outputs has, for this purpose, unknown outputs of its own, so `hashOutputsOrInputMaskedDerivation` is stuck on it in turn, and anything depending on it must also defer.
The condition therefore propagates downstream from the floating output that caused it.

Deferral is resolved by building, not by revisiting the same derivation.
Once the offending inputs are built, their content addresses are known, and the derivation can be [resolved](https://nix.dev/manual/nix/latest/store/resolution.html): its inputs are replaced by the plain store paths they turned out to denote.
The resolved derivation is a *different* derivation, with its own store path --- necessarily so, since it has different bytes.
It has no input derivations left to be stuck on, so its input addresses are computable, and it is what actually gets built.

> **Note**
>
> Nothing gates deferred outputs themselves.
> They only *arise* downstream of [floating content-addressed](./content-address.md#floating) outputs.

## Related cairns

- [[nix-reference]]
