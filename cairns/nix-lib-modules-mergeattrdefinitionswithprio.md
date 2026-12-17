+++
name = "nix-lib-modules-mergeattrdefinitionswithprio"
description = "lib.modules.mergeAttrDefinitionsWithPrio -- Merge an option's definitions in a way that preserves the priority of the individual attributes in the option value."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-mergeattrdefinitionswithprio"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.mergeAttrDefinitionsWithPrio

source: https://noogle.dev/f/lib/modules/mergeAttrDefinitionsWithPrio/ (fetched 2026-12-08T03:42:58Z, noogle's nixpkgs master, not the pin this reference was generated from)

### mergeAttrDefinitionsWithPrio

## lib.modules.mergeAttrDefinitionsWithPrio

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Merge an option's definitions in a way that preserves the priority of the individual attributes in the option value.

This does not account for all option semantics, such as readOnly.

### Inputs

`opt`

1. Function argument

### Type

```
mergeAttrDefinitionsWithPrio :: Option -> { [String] :: { highestPrio :: Int; value :: Any; } }

```

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
mergeAttrDefinitionsWithPrio =
    opt:
    let
      defsByAttr = concatLists (
        concatMap (
          { value, ... }@def:
          map (mapAttrsToList (
            k: value: {
              ${k} = def // {
                inherit value;
              };
            }
          )) (pushDownProperties value)
        ) opt.definitionsWithLocations
      );
    in
    assert opt.type.name == "attrsOf" || opt.type.name == "lazyAttrsOf";
    zipAttrsWith (
      k: v:
      let
        merging = mergeDefinitions (opt.loc ++ [ k ]) opt.type.nestedTypes.elemType v;
      in
      {
        value = merging.mergedValue;
        highestPrio = merging.defsFinal'.highestPrio;
      }
    ) defsByAttr;

```
