---
source: cairns/nixpkgs-man-languages-frameworks-agda-maintaining-the-agda-package-set-on-nixpkgs.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-agda-maintaining-the-agda-package-set-on-nixpkgs

> nixpkgs manual, languages-frameworks/agda.section.md: Maintaining the Agda package set on Nixpkgs -- We are aiming at providing all common Agda libraries as packages on `nixpkgs`, and keeping them up to date.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/agda.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#maintaining-the-agda-package-set-on-nixpkgs

## Maintaining the Agda package set on Nixpkgs {#maintaining-the-agda-package-set-on-nixpkgs}

We are aiming at providing all common Agda libraries as packages on `nixpkgs`,
and keeping them up to date.
Contributions and maintenance help is always appreciated,
but the maintenance effort is typically low since the Agda ecosystem is quite small.

The `nixpkgs` Agda package set tries to take up a role similar to that of [Stackage](https://www.stackage.org/) in the Haskell world.
It is a curated set of libraries that:

1. Always work together.
2. Are as up-to-date as possible.

While the Haskell ecosystem is huge, and Stackage is highly automated,
the Agda package set is small and can (still) be maintained by hand.

## Related cairns

- [[nix-reference]]
