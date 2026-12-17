+++
name = "nix-lib-systems-architectures-predicates-sse4-asupport"
description = "lib.systems.architectures.predicates.sse4_aSupport -- sse4_aSupport lib.systems.architectures.predicates.sse4_aSupport Docs pulled from | This Revision | 16 minutes ago Applied 1 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-systems-architectures-predicates-sse4-asupport"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.systems.architectures.predicates.sse4_aSupport

source: https://noogle.dev/f/lib/systems/architectures/predicates/sse4_aSupport/ (fetched 2026-12-08T03:49:27Z, noogle's nixpkgs master, not the pin this reference was generated from)

### sse4_aSupport

## lib.systems.architectures.predicates.sse4_aSupport

Docs pulled from | This Revision | 16 minutes ago

###### Applied 1 times

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

-

Improve position tracking

Contribute to Noogle

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
x: builtins.elem feature features.${x} or [ ]

```
