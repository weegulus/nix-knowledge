---
source: cairns/nixpkgs-man-languages-frameworks-swift-accessing-properties-of-the-swift-platform.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-swift-accessing-properties-of-the-swift-platform

> nixpkgs manual, languages-frameworks/swift.section.md: Accessing properties of the Swift platform -- The architecture, platform, and triple used by Swift is available as attributes on the build/host/targetPlatform for the `stdenv`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/swift.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-swift-platform-properties

### Accessing properties of the Swift platform {#ssec-swift-platform-properties}

The architecture, platform, and triple used by Swift is available as attributes on the build/host/targetPlatform for the `stdenv`.

- `stdenv.<platform>.swift.platform`: The Swift platform (e.g., `macosx` for macOS, `linux` for Linux, etc).
- `stdenv.<platform>.swift.arch`: The Swift architecture (e.g., `arm64` for Darwin or `aarch64` for Linux, `x86_64`, etc).
- `stdenv.<platform>.swift.triple`: The triple used by Swift.
  This is the same as `stdenv.<platform>.config` except on Darwin.
  On Darwin, it uses the OS name instead of `darwin` and includes the deployment target (e.g., `arm64-apple-macosx14.0`).

## Related cairns

- [[nix-reference]]
