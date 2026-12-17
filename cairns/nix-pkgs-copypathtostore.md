+++
name = "nix-pkgs-copypathtostore"
description = "pkgs.copyPathToStore -- Copy a path to the Nix store."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-copypathtostore"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.copyPathToStore

source: https://noogle.dev/f/pkgs/copyPathToStore/ (fetched 2026-12-08T03:59:05Z, noogle's nixpkgs master, not the pin this reference was generated from)

### copyPathToStore

## pkgs.copyPathToStore

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Copy a path to the Nix store. Nix automatically copies files to the store before stringifying paths. If you need the store path of a file, `${copyPathToStore <path>}` can be shortened to `${<path>}`.

##### Noogle detected

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

### Implementation

The following is the current implementation of this function.

```
copyPathToStore = builtins.filterSource (p: t: true);

```
