---
source: cairns/manix-man-store-derivation-outputs-input-address-hashoutputsorinputmaskedderivation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-store-derivation-outputs-input-address-hashoutputsorinputmaskedderivation

> manix 2.37.0pre-5cc4538 manual, store/derivation/outputs/input-address.md: `hashOutputsOrInputMaskedDerivation` -- `hashOutputsOrInputMaskedDerivation` consists of two main cases, based on whether the outputs of the derivation are to be input-addressed or content-addressed.

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/store/derivation/outputs/input-address.md`

### `hashOutputsOrInputMaskedDerivation`

`hashOutputsOrInputMaskedDerivation` consists of two main cases, based on whether the outputs of the derivation are to be input-addressed or content-addressed.

#### Input-addressed outputs case

In the input-addressed case, it just calls `hashInputMaskedDerivation`, and returns that derivation hash.
This makes `hashInputMaskedDerivation` and `hashOutputsOrInputMaskedDerivation` mutually-recursive.

> **Note**
>
> In this case, `hashInputMaskedDerivation` is being called on a *complete* input-addressing derivation that already has its output paths calculated: it is not output masked, so it is input-masked only, not fully masked.
> The input masking takes place anyways.

#### Content-addressed outputs case

If the outputs are [content-addressed](./content-address.md), then it computes a hash for each output derived from the content-address of that output.

> **Note**
>
> In the [fixed](./content-address.md#fixed) content-addressing case, the outputs' content addresses are statically specified in advance, so this always just works.
> (The fixed case is what the pseudo-code shows.)
>
> In the [floating](./content-address.md#floating) case, the content addresses are not specified in advance.
> This is what the "or get from [build trace](https://nix.dev/manual/nix/latest/store/build-trace.html) if floating" comment refers to.
> In this case, the algorithm is *stuck* until the input in question is built, and we know what the actual contents of the output in question is.
>
> That is OK however, because there is no problem with delaying the assigning of input addresses (which, remember, is what `hashInputMaskedDerivation` is ultimately for) until all inputs are known.

## Related cairns

- [[nix-reference]]
