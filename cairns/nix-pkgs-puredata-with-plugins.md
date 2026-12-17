+++
name = "nix-pkgs-puredata-with-plugins"
description = "pkgs.puredata-with-plugins -- puredata-with-plugins pkgs.puredata-with-plugins Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-puredata-with-plugins"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.puredata-with-plugins

source: https://noogle.dev/f/pkgs/puredata-with-plugins/ (fetched 2026-12-08T04:07:20Z, noogle's nixpkgs master, not the pin this reference was generated from)

### puredata-with-plugins

## pkgs.puredata-with-plugins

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
plugins: callPackage ../by-name/pu/puredata/wrapper.nix { inherit plugins; }

```
