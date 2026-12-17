+++
name = "nix-lib-modules-sortproperties"
description = "lib.modules.sortProperties -- Sort a list of properties."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-sortproperties", "lib-sortproperties"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.sortProperties

source: https://noogle.dev/f/lib/modules/sortProperties/ (fetched 2026-12-08T03:43:41Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.sortProperties`

### sortProperties

## lib.modules.sortProperties

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Sort a list of properties. The sort priority of a property is defaultOrderPriority by default, but can be overridden by wrapping the property using mkOrder.

### Inputs

`defs`

1. Function argument

##### Noogle detected

### Aliases

- lib.sortProperties

### Implementation

The following is the current implementation of this function.

```
sortProperties =
    defs:
    let
      strip =
        def:
        if def.value._type or "" == "order" then
          def
          // {
            value = def.value.content;
            priority = def.value.priority;
          }
        else
          def;
      defs' = map strip defs;
      compare = a: b: (a.priority or defaultOrderPriority) < (b.priority or defaultOrderPriority);
    in
    sort compare defs';

```
