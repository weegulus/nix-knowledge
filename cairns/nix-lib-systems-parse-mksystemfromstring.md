+++
name = "nix-lib-systems-parse-mksystemfromstring"
description = "lib.systems.parse.mkSystemFromString -- mkSystemFromString lib.systems.parse.mkSystemFromString Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-systems-parse-mksystemfromstring"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.systems.parse.mkSystemFromString

source: https://noogle.dev/f/lib/systems/parse/mkSystemFromString/ (fetched 2026-12-08T03:51:30Z, noogle's nixpkgs master, not the pin this reference was generated from)

### mkSystemFromString

## lib.systems.parse.mkSystemFromString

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
s: mkSystem (mkSystemFromSkeleton (mkSkeletonFromList (splitString "-" s)))

```
