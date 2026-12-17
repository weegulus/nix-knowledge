+++
name = "nix-pkgs-rustpackages-buildrustpackages-rustplatform-overridescope"
description = "pkgs.rustPackages.buildRustPackages.rustPlatform.overrideScope -- overridden."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-rustpackages-buildrustpackages-rustplatform-overridescope", "pkgs-beampackages-beampackages-overridescope", "pkgs-beampackages-overridescope", "pkgs-dotnetcorepackages-overridescope", "pkgs-python3packages-overridescope", "pkgs-rustpackages-rustplatform-overridescope"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.rustPackages.buildRustPackages.rustPlatform.overrideScope

source: https://noogle.dev/f/pkgs/rustPackages/buildRustPackages/rustPlatform/overrideScope/ (fetched 2026-12-08T04:09:00Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `pkgs.beamPackages.beamPackages.overrideScope`, `pkgs.beamPackages.overrideScope`, `pkgs.dotnetCorePackages.overrideScope`, `pkgs.python3Packages.overrideScope`, `pkgs.rustPackages.rustPlatform.overrideScope`

### overrideScope

## pkgs.rustPackages.buildRustPackages.rustPlatform.overrideScope

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

overridden.

##### Noogle detected

### Aliases

- pkgs.beamPackages.overrideScope
- pkgs.beamPackages.beamPackages.overrideScope
- pkgs.dotnetCorePackages.overrideScope
- pkgs.python3Packages.overrideScope
- pkgs.rustPackages.rustPlatform.overrideScope

### Implementation

The following is the current implementation of this function.

```
overrideScope =
          g:
          (makeScopeWithSplicing' { inherit splicePackages newScope; } {
            inherit otherSplices keep extra;
            f = extends g f;
          });

```
