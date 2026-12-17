+++
name = "nix-pkgs-runcommand"
description = "pkgs.runCommand -- See https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-runCommand Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-runcommand"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.runCommand

source: https://noogle.dev/f/pkgs/runCommand/ (fetched 2026-12-08T04:08:31Z, noogle's nixpkgs master, not the pin this reference was generated from)

### runCommand

## pkgs.runCommand

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

See https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-runCommand

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
runCommand =
    name: env:
    runCommandWith {
      stdenv = stdenvNoCC;
      runLocal = false;
      inherit name;
      derivationArgs = env;
    };

```
