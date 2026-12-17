+++
name = "nix-lib-types-nonemptylistof"
description = "lib.types.nonEmptyListOf -- nonEmptyListOf lib.types.nonEmptyListOf Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-nonemptylistof"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.nonEmptyListOf

source: https://noogle.dev/f/lib/types/nonEmptyListOf/ (fetched 2026-12-08T03:54:29Z, noogle's nixpkgs master, not the pin this reference was generated from)

### nonEmptyListOf

## lib.types.nonEmptyListOf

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
elemType:
    let
      list = addCheck (lib.types.listOf elemType) (l: l != [ ]);
    in
    list
    // {
      description = "non-empty ${optionDescriptionPhrase (class: class == "noun") list}";
      emptyValue = { }; # no .value attr, meaning unset
      substSubModules = m: nonEmptyListOf (elemType.substSubModules m);
    }

```
