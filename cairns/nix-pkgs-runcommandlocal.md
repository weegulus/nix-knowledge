+++
name = "nix-pkgs-runcommandlocal"
description = "pkgs.runCommandLocal -- See https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-runCommandLocal Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-runcommandlocal"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.runCommandLocal

source: https://noogle.dev/f/pkgs/runCommandLocal/ (fetched 2026-12-08T04:08:34Z, noogle's nixpkgs master, not the pin this reference was generated from)

### runCommandLocal

## pkgs.runCommandLocal

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

See https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-runCommandLocal

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
runCommandLocal =
    name: env:
    runCommandWith {
      stdenv = stdenvNoCC;
      runLocal = true;
      inherit name;
      derivationArgs = env;
    };

```
