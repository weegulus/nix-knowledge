+++
name = "nix-pkgs-newscope"
description = "pkgs.newScope -- newScope pkgs.newScope Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-newscope"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.newScope

source: https://noogle.dev/f/pkgs/newScope/ (fetched 2026-12-08T04:06:56Z, noogle's nixpkgs master, not the pin this reference was generated from)

### newScope

## pkgs.newScope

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
extra: lib.callPackageWith (pkgsForCall // extra)

```
