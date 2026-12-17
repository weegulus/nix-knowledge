+++
name = "nixpkgs-man-languages-frameworks-rust-building-a-package-in-debug-mode"
description = "nixpkgs manual, languages-frameworks/rust.section.md: Building a package in `debug` mode -- By default, `buildRustPackage` will use `release` mode for builds."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/rust.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#building-a-package-in-debug-mode

### Building a package in `debug` mode {#building-a-package-in-debug-mode}

By default, `buildRustPackage` will use `release` mode for builds. If a package
should be built in `debug` mode, it can be configured like so:

```nix
rustPlatform.buildRustPackage {
  # ...
  buildType = "debug";
}
```

In this scenario, the `checkPhase` will be ran in `debug` mode as well.
