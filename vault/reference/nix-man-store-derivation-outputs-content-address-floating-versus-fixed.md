---
source: cairns/nix-man-store-derivation-outputs-content-address-floating-versus-fixed.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-derivation-outputs-content-address-floating-versus-fixed

> nix 2.35.6+jobserver (live) manual, store/derivation/outputs/content-address.md: Floating versus Fixed -- While the distinction between content- and input-addressing is one of *mechanism*, the distinction between fixed and floating content addressing is more one...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/derivation/outputs/content-address.md`
url: https://nix.dev/manual/nix/latest/store/derivation/outputs/content-address.html

### Floating versus Fixed

While the distinction between content- and input-addressing is one of *mechanism*, the distinction between fixed and floating content addressing is more one of *policy*.
A fixed output that passes its content address check is just like a floating output.
It is only in the potential for that check to fail that they are different.

> **Design Note**
>
> In a future world where floating content-addressing is also stable, we in principle no longer need separate [fixed](#fixed) content-addressing.
> Instead, we could always use floating content-addressing, and separately assert the precise value content address of a given store object to be used as an input (of another derivation).
> A stand-alone assertion object of this sort is not yet implemented, but its possible creation is tracked in [issue #11955](https://github.com/NixOS/nix/issues/11955).
>
> In the current version of Nix, fixed outputs which fail their hash check are still registered as valid store objects, just not registered as outputs of the derivation which produced them.
> This is an optimization that means if the wrong output hash is specified in a derivation, and then the derivation is recreated with the right output hash, derivation does not need to be rebuilt &mdash; avoiding downloading potentially large amounts of data twice.
> This optimisation prefigures the design above:
> If the output hash assertion was removed outside the derivation itself, Nix could additionally not only register that outputted store object like today, but could also make note that derivation did in fact successfully download some data.
For example, for the "fetch URL" example above, making such a note is tantamount to recording what data is available at the time of download at the given URL.
> It would only be when Nix subsequently tries to build something with that (refining our example) downloaded source code that Nix would be forced to check the output hash assertion, preventing it from e.g. building compromised malware.
>
> Recapping, Nix would
>
> 1. successfully download data
> 2. insert that data into the store
> 3. associate (presumably with some sort of expiration policy) the downloaded data with the derivation that downloaded it
>
> But only use the downloaded store object in subsequent derivations that depended upon the assertion if the assertion passed.
>
> This possible future extension is included to illustrate this distinction:

[input addressing]: ./input-address.md
[xp-feature-ca-derivations]: https://nix.dev/manual/nix/latest/development/experimental-features.html#xp-feature-ca-derivations
[xp-feature-git-hashing]: https://nix.dev/manual/nix/latest/development/experimental-features.html#xp-feature-git-hashing
[xp-feature-impure-derivations]: https://nix.dev/manual/nix/latest/development/experimental-features.html#xp-feature-impure-derivations

## Related cairns

- [[nix-reference]]
