+++
name = "nix-lib-types-settype"
description = "lib.types.setType -- setType lib.types.setType Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-settype", "lib-settype"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.setType

source: https://noogle.dev/f/lib/types/setType/ (fetched 2026-12-08T03:54:40Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.setType`

### setType

## lib.types.setType

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.setType

### Implementation

The following is the current implementation of this function.

```
typeName: value:
    value
    // {
      _type = typeName;
    }

```
