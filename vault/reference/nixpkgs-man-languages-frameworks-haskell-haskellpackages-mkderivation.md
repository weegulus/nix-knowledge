---
source: cairns/nixpkgs-man-languages-frameworks-haskell-haskellpackages-mkderivation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-haskell-haskellpackages-mkderivation

> nixpkgs manual, languages-frameworks/haskell.section.md: `haskellPackages.mkDerivation` -- Every Haskell package set has its own Haskell-aware `mkDerivation` which is used to build its packages.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/haskell.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#haskell-mkderivation

## `haskellPackages.mkDerivation` {#haskell-mkderivation}

Every Haskell package set has its own Haskell-aware `mkDerivation` which is used
to build its packages. Generally you won't have to interact with this builder
since [cabal2nix](#haskell-cabal2nix) can generate packages
using it for an arbitrary cabal package definition. Still it is useful to know
the parameters it takes when you need to
[override](#haskell-overriding-haskell-packages) a generated Nix expression.

`haskellPackages.mkDerivation` is a wrapper around `stdenv.mkDerivation` which
re-defines the default phases to be Haskell-aware and handles dependency
specification, test suites, benchmarks etc. by compiling and invoking the
package's `Setup.hs`. It does *not* use or invoke the `cabal-install` binary,
but uses the underlying `Cabal` library instead.

## Related cairns

- [[nix-reference]]
