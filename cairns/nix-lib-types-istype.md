+++
name = "nix-lib-types-istype"
description = "lib.types.isType -- isType lib.types.isType Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-istype", "lib-istype"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.isType

source: https://noogle.dev/f/lib/types/isType/ (fetched 2026-12-08T03:54:21Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.isType`

### isType

## lib.types.isType

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.isType

### Implementation

The following is the current implementation of this function.

```
type: x: (x._type or "") == type

```
