+++
name = "nix-pkgs-copypathstostore"
description = "pkgs.copyPathsToStore -- Copy a list of paths to the Nix store."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-copypathstostore"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.copyPathsToStore

source: https://noogle.dev/f/pkgs/copyPathsToStore/ (fetched 2026-12-08T03:59:06Z, noogle's nixpkgs master, not the pin this reference was generated from)

### copyPathsToStore

## pkgs.copyPathsToStore

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Copy a list of paths to the Nix store.

##### Noogle detected

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

### Implementation

The following is the current implementation of this function.

```
copyPathsToStore = map copyPathToStore;

```
