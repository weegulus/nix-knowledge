+++
name = "nix-lib-modules-filteroverrides-prime"
description = "lib.modules.filterOverrides' -- filterOverrides' lib.modules.filterOverrides' Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-filteroverrides-prime"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.filterOverrides'

source: https://noogle.dev/f/lib/modules/filterOverrides'/ (fetched 2026-12-08T03:42:47Z, noogle's nixpkgs master, not the pin this reference was generated from)

### filterOverrides'

## lib.modules.filterOverrides'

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
defs:
    # Optimize for the singleton case, equivalent to the `else` clause.
    if length defs == 1 then
      {
        values = map strip defs;
        highestPrio = getPrio (head defs);
      }
    else
      let
        highestPrio = foldl' (prio: def: min (getPrio def) prio) 9999 defs;
      in
      {
        values = concatMap (def: if getPrio def == highestPrio then [ (strip def) ] else [ ]) defs;
        inherit highestPrio;
      }

```
