+++
name = "nix-pkgs-nuspellwithdicts"
description = "pkgs.nuspellWithDicts -- nuspellWithDicts pkgs.nuspellWithDicts Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-nuspellwithdicts"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.nuspellWithDicts

source: https://noogle.dev/f/pkgs/nuspellWithDicts/ (fetched 2026-12-08T04:07:01Z, noogle's nixpkgs master, not the pin this reference was generated from)

### nuspellWithDicts

## pkgs.nuspellWithDicts

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
dicts:
    lib.warn "nuspellWithDicts is deprecated, please use nuspell.withDicts instead." nuspell.withDicts (
      _: dicts
    )

```
