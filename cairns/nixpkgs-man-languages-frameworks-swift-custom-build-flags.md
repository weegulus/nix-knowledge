+++
name = "nixpkgs-man-languages-frameworks-swift-custom-build-flags"
description = "nixpkgs manual, languages-frameworks/swift.section.md: Custom build flags -- If you'd like to build a different configuration than `release`:"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/swift.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-swiftpm-custom-build-flags

### Custom build flags {#ssec-swiftpm-custom-build-flags}

If you'd like to build a different configuration than `release`:

```nix
{ swiftpmBuildConfig = "debug"; }
```

It is also possible to provide additional flags to `swift build`:

```nix
{ swiftpmFlags = [ "--disable-dead-strip" ]; }
```

The default `buildPhase` already passes `-j` for parallel building.

If these two customization options are insufficient, provide your own `buildPhase` that invokes `swift build`.
