+++
name = "nix-lib-misc-mergeattrsbyfuncdefaults"
description = "lib.misc.mergeAttrsByFuncDefaults -- mergeAttrsByFuncDefaults lib.misc.mergeAttrsByFuncDefaults Docs pulled from | This Revision | 16 minutes ago Deprecated Applied 2 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-mergeattrsbyfuncdefaults", "lib-mergeattrsbyfuncdefaults"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.mergeAttrsByFuncDefaults

source: https://noogle.dev/f/lib/misc/mergeAttrsByFuncDefaults/ (fetched 2026-12-08T03:41:37Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mergeAttrsByFuncDefaults`

### mergeAttrsByFuncDefaults

## lib.misc.mergeAttrsByFuncDefaults

Docs pulled from | This Revision | 16 minutes ago

Deprecated

###### Applied 2 times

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

- lib.mergeAttrsByFuncDefaults

### Implementation

The following is the current implementation of this function.

```
list:
    let
      foldl' = n: if n == -1 then nul else op (foldl' (n - 1)) (elemAt list n);
    in
    foldl' (length list - 1)

```
