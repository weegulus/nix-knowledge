+++
name = "nix-lib-types-numbers-between"
description = "lib.types.numbers.between -- between lib.types.numbers.between Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-numbers-between"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.numbers.between

source: https://noogle.dev/f/lib/types/numbers/between/ (fetched 2026-12-08T03:54:31Z, noogle's nixpkgs master, not the pin this reference was generated from)

### between

## lib.types.numbers.between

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
        assert lowest <= highest || throw "numbers.between: lowest must be smaller than highest";
        addCheck number (x: x >= lowest && x <= highest)
        // {
          name = "numberBetween";
          description = "integer or floating point number between ${betweenDesc lowest highest}";
        }

```
