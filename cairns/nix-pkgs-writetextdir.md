+++
name = "nix-pkgs-writetextdir"
description = "pkgs.writeTextDir -- or https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-text-writing Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-writetextdir"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.writeTextDir

source: https://noogle.dev/f/pkgs/writeTextDir/ (fetched 2026-12-08T04:12:33Z, noogle's nixpkgs master, not the pin this reference was generated from)

### writeTextDir

## pkgs.writeTextDir

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

or https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-text-writing

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
writeTextDir =
    path: text:
    writeTextFile {
      inherit text;
      name = baseNameOf path;
      destination = "/${path}";
    };

```
