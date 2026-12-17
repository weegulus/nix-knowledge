---
source: cairns/nixpkgs-man-languages-frameworks-swift-module-search-paths.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-swift-module-search-paths

> nixpkgs manual, languages-frameworks/swift.section.md: Module search paths -- The Swift compiler executables are patched to find the C and C++ standard libraries associated with its target platform, but they are not wrapped.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/swift.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-swift-module-search-paths

## Module search paths {#ssec-swift-module-search-paths}

The Swift compiler executables are patched to find the C and C++ standard libraries associated with its target platform, but they are not wrapped.
They will not find your application’s dependencies automatically in the Nix store.
Your build system is expected to handle this for you.

SwiftPM provides a hook that scans the `buildInputs` of your package derivation for specific directories where the Swift modules are placed by convention.
These directories are added automatically to `swiftpmFlags` when the hook runs.
Swift in Nixpkgs follows a few conventions when installing dependencies:

- Libraries (both shared and static) are installed to `lib`.
  This differs from upstream packaging, but it matches how other langauges are packaged in Nixpkgs.
  This allows Swift packages to take advantage of existing tooling that expects libraries to be installed in this standard location.
- Modules are installed to `lib/swift/<platform>` where `<platform>` is the Swift platform for your host platform (e.g., `lib/swift/macosx` or `lib/swift/linux`).
  Note that Linux modules may be installed in a directory specific to the target architecture(e.g., `lib/swift/linux/x86_64`), but this is uncommon.
  Upstream Swift appears to be moving away from this convention.

## Related cairns

- [[nix-reference]]
