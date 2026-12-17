---
source: cairns/nixpkgs-man-languages-frameworks-octave-handling-dependencies.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-octave-handling-dependencies

> nixpkgs manual, languages-frameworks/octave.section.md: Handling Dependencies -- In Octave packages, there are four sets of dependencies that can be specified: `nativeBuildInputs` : Just like other packages, `nativeBuildInputs` is intende...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/octave.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sssec-octave-handling-dependencies

### Handling Dependencies {#sssec-octave-handling-dependencies}

In Octave packages, there are four sets of dependencies that can be specified:

`nativeBuildInputs`
: Just like other packages, `nativeBuildInputs` is intended for architecture-dependent build-time-only dependencies.

`buildInputs`
: Like other packages, `buildInputs` is intended for architecture-independent build-time-only dependencies.

`propagatedBuildInputs`
: Similar to other packages, `propagatedBuildInputs` is intended for packages that are required for both building and running of the package.
See [Symbolic](https://github.com/NixOS/nixpkgs/blob/master/pkgs/development/octave-modules/symbolic/default.nix) for how this works and why it is needed.

`requiredOctavePackages`
: This is a special dependency that ensures the specified Octave packages are dependent on others, and are made available simultaneously when loading them in Octave.

## Related cairns

- [[nix-reference]]
