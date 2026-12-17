+++
name = "nix-lib-modules-mkaliasandwrapdefswithpriority"
description = "lib.modules.mkAliasAndWrapDefsWithPriority -- If a priority is not set, it assumes a priority of defaultOverridePriority."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-mkaliasandwrapdefswithpriority"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.mkAliasAndWrapDefsWithPriority

source: https://noogle.dev/f/lib/modules/mkAliasAndWrapDefsWithPriority/ (fetched 2026-12-08T03:43:07Z, noogle's nixpkgs master, not the pin this reference was generated from)

### mkAliasAndWrapDefsWithPriority

## lib.modules.mkAliasAndWrapDefsWithPriority

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

If a priority is not set, it assumes a priority of defaultOverridePriority.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
mkAliasAndWrapDefsWithPriority =
    wrap: option:
    let
      prio = option.highestPrio or defaultOverridePriority;
      defsWithPrio = map (mkOverride prio) option.definitions;
    in
    mkIf option.isDefined (wrap (mkMerge defsWithPrio));

```
