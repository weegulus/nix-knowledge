+++
name = "nix-lib-types-ints-between"
description = "lib.types.ints.between -- between lib.types.ints.between Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-ints-between"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.ints.between

source: https://noogle.dev/f/lib/types/ints/between/ (fetched 2026-12-08T03:54:18Z, noogle's nixpkgs master, not the pin this reference was generated from)

### between

## lib.types.ints.between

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
lowest: highest:
        assert lowest <= highest || throw "ints.between: lowest must be smaller than highest";
        addCheck int (x: x >= lowest && x <= highest)
        // {
          name = "intBetween";
          description = "integer between ${betweenDesc lowest highest}";
        }

```
