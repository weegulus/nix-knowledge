---
source: cairns/nixpkgs-man-build-helpers-testers-hascmakeconfigmodules.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-testers-hascmakeconfigmodules

> nixpkgs manual, build-helpers/testers.chapter.md: `hasCmakeConfigModules` -- Checks whether a package exposes a given list of `*config.cmake` modules.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/testers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#tester-hasCmakeConfigModules

## `hasCmakeConfigModules` {#tester-hasCmakeConfigModules}

Checks whether a package exposes a given list of `*config.cmake` modules.
If the `moduleNames` argument is omitted, `hasCmakeConfigModules` will use `meta.cmakeConfigModules`.
Note the moduleNames used in cmake find_package are case sensitive.

:::{.example #ex-hascmakeconfigmodules-defaultvalues}

## Related cairns

- [[nix-reference]]
