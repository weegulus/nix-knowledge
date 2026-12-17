---
source: cairns/nixpkgs-man-languages-frameworks-rocq-creating-custom-coq-environments-with-rocq-core-wi-730a16.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-rocq-creating-custom-coq-environments-with-rocq-core-wi-730a16

> nixpkgs manual, languages-frameworks/rocq.section.md: Creating custom Coq environments with `rocq-core.withPackages` -- The `rocq-core.withPackages` function provides a convenient way to create a Rocq environment that includes additional Rocq packages.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/rocq.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#coq-withPackages

## Creating custom Coq environments with `rocq-core.withPackages` {#coq-withPackages}

The `rocq-core.withPackages` function provides a convenient way to create a Rocq environment that includes additional Rocq packages. This is similar to how `python.withPackages` works for Python environments.

The function takes a function that receives the Rocq package set and returns a list of packages. It returns a wrapped Rocq environment where the Rocq binaries (`rocq`, etc.) are configured with the appropriate environment variables to find the packages.

## Related cairns

- [[nix-reference]]
