+++
name = "nix-lib-modules-fixmergemodules"
description = "lib.modules.fixMergeModules -- Compatibility."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-fixmergemodules", "lib-fixmergemodules"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.fixMergeModules

source: https://noogle.dev/f/lib/modules/fixMergeModules/ (fetched 2026-12-08T03:42:48Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.fixMergeModules`

### fixMergeModules

## lib.modules.fixMergeModules

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Compatibility.

### Inputs

`modules`

1. Function argument

`args`

2. Function argument

##### Noogle detected

### Aliases

- lib.fixMergeModules

### Implementation

The following is the current implementation of this function.

```
fixMergeModules =
    modules: args:
    evalModules {
      inherit modules args;
      check = false;
    };

```
