+++
name = "nix-lib-misc-mergeattrsbyfuncdefaultsclean"
description = "lib.misc.mergeAttrsByFuncDefaultsClean -- mergeAttrsByFuncDefaultsClean lib.misc.mergeAttrsByFuncDefaultsClean Docs pulled from | This Revision | 16 minutes ago Deprecated Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-mergeattrsbyfuncdefaultsclean", "lib-mergeattrsbyfuncdefaultsclean"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.mergeAttrsByFuncDefaultsClean

source: https://noogle.dev/f/lib/misc/mergeAttrsByFuncDefaultsClean/ (fetched 2026-12-08T03:41:39Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mergeAttrsByFuncDefaultsClean`

### mergeAttrsByFuncDefaultsClean

## lib.misc.mergeAttrsByFuncDefaultsClean

Docs pulled from | This Revision | 16 minutes ago

Deprecated

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.mergeAttrsByFuncDefaultsClean

### Implementation

The following is the current implementation of this function.

```
list: removeAttrs (mergeAttrsByFuncDefaults list) [ "mergeAttrBy" ]

```
