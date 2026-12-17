---
source: cairns/nixpkgs-man-languages-frameworks-chicken-cross-compilation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-chicken-cross-compilation

> nixpkgs manual, languages-frameworks/chicken.section.md: Cross-Compilation -- The example above and the eggs of CHICKEN 5 and 6 cross-compile, for example `pkgsCross.aarch64-multiplatform.chickenPackages_5.chickenEggs.base64`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/chicken.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-chicken-cross

## Cross-Compilation {#sec-chicken-cross}

The example above and the eggs of CHICKEN 5 and 6 cross-compile, for example
`pkgsCross.aarch64-multiplatform.chickenPackages_5.chickenEggs.base64`. List
eggs in `buildInputs` only, as for a native build. Compiling `(import foo)`
loads the import library of `foo` into the compiler, so the cross CHICKEN needs
`foo` built for the build platform, which each egg propagates.

## Related cairns

- [[nix-reference]]
