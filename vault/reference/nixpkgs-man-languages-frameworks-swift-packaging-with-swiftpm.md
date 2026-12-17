---
source: cairns/nixpkgs-man-languages-frameworks-swift-packaging-with-swiftpm.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-swift-packaging-with-swiftpm

> nixpkgs manual, languages-frameworks/swift.section.md: Packaging with SwiftPM -- Nixpkgs includes two ways to package dependencies for Swift applications: `fetchSwiftPMDeps` and `swiftpm2nix`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/swift.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-swift-packaging-with-swiftpm

## Packaging with SwiftPM {#ssec-swift-packaging-with-swiftpm}

Nixpkgs includes two ways to package dependencies for Swift applications: `fetchSwiftPMDeps` and `swiftpm2nix`.
While `swiftpm2nix` is not deprecated, using `fetchSwiftPMDeps` is preferred because it is easier to use and does not (usually) require shipping extra files with your package.

## Related cairns

- [[nix-reference]]
