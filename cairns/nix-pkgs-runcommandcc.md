+++
name = "nix-pkgs-runcommandcc"
description = "pkgs.runCommandCC -- See https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-runCommandCC Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-runcommandcc"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.runCommandCC

source: https://noogle.dev/f/pkgs/runCommandCC/ (fetched 2026-12-08T04:08:33Z, noogle's nixpkgs master, not the pin this reference was generated from)

### runCommandCC

## pkgs.runCommandCC

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

See https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-runCommandCC

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
runCommandCC =
    name: env:
    runCommandWith {
      stdenv = stdenv;
      runLocal = false;
      inherit name;
      derivationArgs = env;
    };

```
