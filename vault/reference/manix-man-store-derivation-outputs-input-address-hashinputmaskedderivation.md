---
source: cairns/manix-man-store-derivation-outputs-input-address-hashinputmaskedderivation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-store-derivation-outputs-input-address-hashinputmaskedderivation

> manix 2.37.0pre-5cc4538 manual, store/derivation/outputs/input-address.md: `hashInputMaskedDerivation` -- We replace each element in the derivation's `inputDrvOutputs` using data from a call to `hashOutputsOrInputMaskedDerivation` on the `drvPath` of that element.

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/store/derivation/outputs/input-address.md`

### `hashInputMaskedDerivation`

We replace each element in the derivation's `inputDrvOutputs` using data from a call to `hashOutputsOrInputMaskedDerivation` on the `drvPath` of that element.
When `hashOutputsOrInputMaskedDerivation` returns a single drv hash (because the input derivation in question is input-addressing), we simply swap out the `drvPath` for that hash, and keep the same output name.
When `hashOutputsOrInputMaskedDerivation` returns a map of content addresses per-output, we look up the output in question, and pair it with the output name `out`.

That rewriting is the input masking.
The resulting pseudo-derivation (with hashes instead of store paths in `inputDrvs`) is then printed (in the ["ATerm" format](https://nix.dev/manual/nix/latest/protocols/derivation-aterm.html#input-address-encoding)) and hashed, and this becomes the hash of the input-masked derivation.

When calculating output hashes, `hashInputMaskedDerivation` is called on an almost-complete input-addressing derivation, which is just missing its input-addressed outputs paths --- that is, one that is already output masked, making it fully masked.
The derivation hash is then used to calculate output paths for each output, as the [complete store path calculation](https://nix.dev/manual/nix/latest/protocols/store-path.html#fingerprint) specifies: it is the digest of the hashed ATerm that specification calls for, under the `"output:" id` case, where `id` is the output name.
The store object's name is the derivation's name, with `-` and the output name appended --- unless the output is named `out`, in which case the derivation's name is used as-is.

Note that one derivation hash serves every output; what distinguishes their paths is only the output name, which enters twice over, as both `id` and part of the name.

Those output paths can then be substituted into the almost-complete input-addressed derivation to complete it.

> **Note**
>
> There may be an unintentional deviation from specification currently implemented in the `(outputHashes[output].toBase16(), "out")` case.
> This is not fatal because the deviation would only apply for content-addressing derivations with more than one output, and that only occurs in the floating case, which is [experimental][xp-feature-ca-derivations].
> Once this bug is fixed, this note will be removed.

## Related cairns

- [[nix-reference]]
