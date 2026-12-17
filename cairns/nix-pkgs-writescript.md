+++
name = "nix-pkgs-writescript"
description = "pkgs.writeScript -- or https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-text-writing Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-writescript"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.writeScript

source: https://noogle.dev/f/pkgs/writeScript/ (fetched 2026-12-08T04:12:24Z, noogle's nixpkgs master, not the pin this reference was generated from)

### writeScript

## pkgs.writeScript

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

or https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-text-writing

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
writeScript =
    name: text:
    writeTextFile {
      inherit name text;
      executable = true;
    };

```
