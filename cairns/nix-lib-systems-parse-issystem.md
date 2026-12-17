+++
name = "nix-lib-systems-parse-issystem"
description = "lib.systems.parse.isSystem -- isSystem lib.systems.parse.isSystem Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-systems-parse-issystem"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.systems.parse.isSystem

source: https://noogle.dev/f/lib/systems/parse/isSystem/ (fetched 2026-12-08T03:51:22Z, noogle's nixpkgs master, not the pin this reference was generated from)

### isSystem

## lib.systems.parse.isSystem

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
v: v._type or null == "system"

```
