---
source: cairns/nixpkgs-man-languages-frameworks-dart-patching-dependencies.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-dart-patching-dependencies

> nixpkgs manual, languages-frameworks/dart.section.md: Patching dependencies -- Some Dart packages require patches or build environment changes.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/dart.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-dart-applications-patching-dependencies

### Patching dependencies {#ssec-dart-applications-patching-dependencies}

Some Dart packages require patches or build environment changes. Package derivations can be customised with the `customSourceBuilders` argument.

A collection of such customisations can be found in Nixpkgs, in the `development/compilers/dart/package-source-builders` directory.

This allows fixes for packages to be shared between all applications that use them. It is strongly recommended to add to this collection instead of including fixes in your application derivation itself.

## Related cairns

- [[nix-reference]]
