---
source: cairns/nix-man-store-resolution-termination.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-resolution-termination

> nix 2.35.6+jobserver (live) manual, store/resolution.md: Termination -- For static derivations graphs, complete resolution is indeed total, because it always terminates for all inputs.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/resolution.md`
url: https://nix.dev/manual/nix/latest/store/resolution.html

## Termination

For static derivations graphs, complete resolution is indeed total, because it always terminates for all inputs.
(A relation that is both total and functional is a function.)

For [dynamic][xp-feature-dynamic-derivations] derivation graphs, however, this is not the case &mdash; resolution is not guaranteed to terminate.
The issue isn't rewriting deriving paths themselves:
a single rewrite to normalize an output deriving path to a constant one always exists, and always proceeds in one step.
The issue is that dynamic derivations (i.e. those that are filled-in the graph by a previous resolution) may have more transitive dependencies than the original derivation.

> **Example**
>
> Suppose we have this deriving path
> ```json
> {
>   "drvPath": {
>     "drvPath": "...-foo.drv",
>     "output": "bar.drv"
>   },
>   "output": "baz"
> }
> ```
> and derivation `foo` is already resolved.
> When we resolve deriving path we'll end up with something like.
> ```json
> {
>   "drvPath": "...-foo-bar.drv",
>   "output": "baz"
> }
> ```
> So far is just an atomic single rewrite, with no termination issues.
> But the derivation `foo-bar` may have its *own* dynamic derivation inputs.
> Resolution must resolve that derivation first before the above deriving path can finally be normalized to a plain `...-foo-bar-baz` store path.

The important thing to notice is that while "build trace" *keys* must be resolved.
The *value* those keys are mapped to have no such constraints.
An arbitrary store object has no notion of being resolved or not.
But, an arbitrary store object can be read back as a derivation (as will in fact be done in case for dynamic derivations / nested output deriving paths).
And those derivations need *not* be resolved.

It is those dynamic non-resolved derivations which are the source of non-termination.
By the same token, they are also the reason why dynamic derivations offer greater expressive power.

[store object]: https://nix.dev/manual/nix/latest/store/store-object.html
[inputs]: https://nix.dev/manual/nix/latest/store/derivation/index.html#inputs
[build trace]: https://nix.dev/manual/nix/latest/store/build-trace.html
[deriving-path]: https://nix.dev/manual/nix/latest/store/derivation/index.html#deriving-path
[xp-feature-dynamic-derivations]: https://nix.dev/manual/nix/latest/development/experimental-features.html#xp-feature-dynamic-derivations

## Related cairns

- [[nix-reference]]
