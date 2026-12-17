+++
name = "nix-pkgs-extend"
description = "pkgs.extend -- Prefer appendOverlays if used repeatedly."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-extend"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.extend

source: https://noogle.dev/f/pkgs/extend/ (fetched 2026-12-08T04:02:26Z, noogle's nixpkgs master, not the pin this reference was generated from)

### extend

## pkgs.extend

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Prefer appendOverlays if used repeatedly.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
extend = f: self.appendOverlays [ f ];

```
