---
source: cairns/nix-man-store-derivation-outputs-content-address-fixed-output-content-addressing.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-derivation-outputs-content-address-fixed-output-content-addressing

> nix 2.35.6+jobserver (live) manual, store/derivation/outputs/content-address.md: Fixed-output content-addressing -- In this case the content address of the *fixed* in advanced by the derivation itself.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/derivation/outputs/content-address.md`
url: https://nix.dev/manual/nix/latest/store/derivation/outputs/content-address.html#fixed

## Fixed-output content-addressing {#fixed}

In this case the content address of the *fixed* in advanced by the derivation itself.
In other words, when the derivation has finished [building](https://nix.dev/manual/nix/latest/store/building.html), and the provisional output' content-address is computed as part of the process to turn it into a *bona fide* store object, the calculated content address must match that given in the derivation, or the build of that derivation will be deemed a failure.

The output spec for an output with a fixed content addresses additionally contains:

- *hash*, the hash expected from digesting the store object's file system objects.
  This hash may be of a freely-chosen hash algorithm (that Nix supports)

> **Design note**
>
> In principle, the output spec could also specify the references the store object should have, since the references and file system objects are equally parts of a content-addressed store object proper that contribute to its content-addressed.
> However, at this time, the references are not done because all fixed content-addressed outputs are required to have no references (including no self-reference).
>
> Also in principle, rather than specifying the references and file system object data with separate hashes, a single hash that constraints both could be used.
> This could be done with the final store path's digest, or better yet, the hash that will become the store path's digest before it is truncated.
>
> These possible future extensions are included to elucidate the core property of fixed-output content addressing --- that all parts of the output must be cryptographically fixed with one or more hashes --- separate from the particulars of the currently-supported store object content-addressing schemes.

## Related cairns

- [[nix-reference]]
