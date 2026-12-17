---
source: cairns/nixpkgs-man-languages-frameworks-qt-packages-supporting-multiple-qt-versions.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-qt-packages-supporting-multiple-qt-versions

> nixpkgs manual, languages-frameworks/qt.section.md: Packages supporting multiple Qt versions -- If your package is a library that can be built with multiple Qt versions, you may want to take Qt modules as separate arguments (`qtbase`, `qtdeclarative` et...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/qt.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#qt-versions

## Packages supporting multiple Qt versions {#qt-versions}

If your package is a library that can be built with multiple Qt versions, you may want to take Qt modules as separate arguments (`qtbase`, `qtdeclarative` etc.), and invoke the package from `pkgs/top-level/qt5-packages.nix` or `pkgs/top-level/qt6-packages.nix` using the respective `callPackage` functions.

Applications should generally be built with upstream's preferred Qt version.

## Related cairns

- [[nix-reference]]
