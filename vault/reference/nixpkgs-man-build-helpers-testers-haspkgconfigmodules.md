---
source: cairns/nixpkgs-man-build-helpers-testers-haspkgconfigmodules.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-testers-haspkgconfigmodules

> nixpkgs manual, build-helpers/testers.chapter.md: `hasPkgConfigModules` -- <!-- Old anchor name so links still work --> [] Checks whether a package exposes a given list of `pkg-config` modules.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/testers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#tester-hasPkgConfigModules

## `hasPkgConfigModules` {#tester-hasPkgConfigModules}

<!-- Old anchor name so links still work -->
[]{#tester-hasPkgConfigModule}
Checks whether a package exposes a given list of `pkg-config` modules.
If the `moduleNames` argument is omitted, `hasPkgConfigModules` will use `meta.pkgConfigModules`.

:::{.example #ex-haspkgconfigmodules-defaultvalues}

## Related cairns

- [[nix-reference]]
