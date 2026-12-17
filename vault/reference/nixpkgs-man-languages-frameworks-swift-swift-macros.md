---
source: cairns/nixpkgs-man-languages-frameworks-swift-swift-macros.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-swift-swift-macros

> nixpkgs manual, languages-frameworks/swift.section.md: Swift Macros -- Nixpkgs includes the stdlib macros (ObservationMacros and SwiftMacros) and FoundationMacros in the toolchain.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/swift.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-swift-macros

## Swift Macros {#ssec-swift-macros}

Nixpkgs includes the stdlib macros (ObservationMacros and SwiftMacros) and FoundationMacros in the toolchain.
Packages that need macros for Apple frameworks on Darwin have two options:
- `open-apple-macros` provides open-source implementations of FoundationModelsMacros and SwiftUIMacros; or
- `darwin.xcode-macros` provides macro libraries from Xcode not otherwise included in the toolchain, but they are unfree.

Add the appropriate package to `buildInputs`.
If you need to manually specify the path for a package because it or its build system invokes `swiftc` directly:

## Related cairns

- [[nix-reference]]
