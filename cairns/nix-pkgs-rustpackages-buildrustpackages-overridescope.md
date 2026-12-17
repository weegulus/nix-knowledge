+++
name = "nix-pkgs-rustpackages-buildrustpackages-overridescope"
description = "pkgs.rustPackages.buildRustPackages.overrideScope -- overrideScope pkgs.rustPackages.buildRustPackages.overrideScope Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-rustpackages-buildrustpackages-overridescope", "pkgs-agdapackages-overridescope", "pkgs-elmpackages-overridescope", "pkgs-emacspackages-overridescope", "pkgs-rustpackages-overridescope"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.rustPackages.buildRustPackages.overrideScope

source: https://noogle.dev/f/pkgs/rustPackages/buildRustPackages/overrideScope/ (fetched 2026-12-08T04:08:42Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `pkgs.agdaPackages.overrideScope`, `pkgs.elmPackages.overrideScope`, `pkgs.emacsPackages.overrideScope`, `pkgs.rustPackages.overrideScope`

### overrideScope

## pkgs.rustPackages.buildRustPackages.overrideScope

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- pkgs.agdaPackages.overrideScope
- pkgs.elmPackages.overrideScope
- pkgs.emacsPackages.overrideScope
- pkgs.rustPackages.overrideScope

### Implementation

The following is the current implementation of this function.

```
g: makeScope newScope (extends g f)

```
