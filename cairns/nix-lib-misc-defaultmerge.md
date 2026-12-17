+++
name = "nix-lib-misc-defaultmerge"
description = "lib.misc.defaultMerge -- defaultMerge lib.misc.defaultMerge Docs pulled from | This Revision | 16 minutes ago Deprecated Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-defaultmerge", "lib-defaultmerge"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.defaultMerge

source: https://noogle.dev/f/lib/misc/defaultMerge/ (fetched 2026-12-08T03:41:03Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.defaultMerge`

### defaultMerge

## lib.misc.defaultMerge

Docs pulled from | This Revision | 16 minutes ago

Deprecated

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.defaultMerge

### Implementation

The following is the current implementation of this function.

```
x: y: x // (defaultMergeArg x y)

```
