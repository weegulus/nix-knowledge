+++
name = "nixpkgs-man-languages-frameworks-swift-installing-packages"
description = "nixpkgs manual, languages-frameworks/swift.section.md: Installing packages -- SwiftPM provides a default install phase that installs any products specified in your package’s `Package.swift`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/swift.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-swiftpm-install-phase

### Installing packages {#ssec-swiftpm-install-phase}

SwiftPM provides a default install phase that installs any products specified in your package’s `Package.swift`.
If your package does not specify any products, which is not uncommon, you will have to manually install them to `out`.
To disable the SwiftPM install phase, include the following in your derivation:

```nix
{ dontUseSwiftpmInstall = true; }
```
