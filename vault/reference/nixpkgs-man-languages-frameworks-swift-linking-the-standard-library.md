---
source: cairns/nixpkgs-man-languages-frameworks-swift-linking-the-standard-library.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-swift-linking-the-standard-library

> nixpkgs manual, languages-frameworks/swift.section.md: Linking the standard library -- The Swift stdlib is packaged separately as `swiftPackages.stdlib`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/swift.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-swift-linking-the-standard-library

### Linking the standard library {#ssec-swift-linking-the-standard-library}

The Swift stdlib is packaged separately as `swiftPackages.stdlib`.
The shared and static libraries are installed to `lib`.
Most tooling in Nixpkgs should find them automatically when linking.
The stdlib provides a hook to change any rpaths pointing to the toolchain to point to the stdlib instead.

The stdlib modules are installed to `lib/swift/<platform>` in the `dev` output of the stdlib package.
These are symlinked together into the `swift` toolchain.
If your build tools locate the modules relative to the `swift` compiler  executable, it should do the right thing automatically.

## Related cairns

- [[nix-reference]]
