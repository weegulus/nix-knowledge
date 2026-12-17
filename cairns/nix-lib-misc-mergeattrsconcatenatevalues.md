+++
name = "nix-lib-misc-mergeattrsconcatenatevalues"
description = "lib.misc.mergeAttrsConcatenateValues -- mergeAttrsConcatenateValues lib.misc.mergeAttrsConcatenateValues Docs pulled from | This Revision | 16 minutes ago Deprecated Applied 1 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-mergeattrsconcatenatevalues", "lib-mergeattrsconcatenatevalues"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.mergeAttrsConcatenateValues

source: https://noogle.dev/f/lib/misc/mergeAttrsConcatenateValues/ (fetched 2026-12-08T03:41:40Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mergeAttrsConcatenateValues`

### mergeAttrsConcatenateValues

## lib.misc.mergeAttrsConcatenateValues

Docs pulled from | This Revision | 16 minutes ago

Deprecated

###### Applied 1 times

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

-

Improve position tracking

Contribute to Noogle

##### Noogle detected

### Aliases

- lib.mergeAttrsConcatenateValues

### Implementation

The following is the current implementation of this function.

```
set1: set2:
    foldr (n: set: if set ? ${n} then setAttr set n (f set.${n} set2.${n}) else set) (set2 // set1) (
      attrNames set2
    )

```
