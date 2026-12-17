+++
name = "nix-lib-misc-closepropagationslow"
description = "lib.misc.closePropagationSlow -- closePropagationSlow lib.misc.closePropagationSlow Docs pulled from | This Revision | 16 minutes ago Deprecated Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-closepropagationslow"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.closePropagationSlow

source: https://noogle.dev/f/lib/misc/closePropagationSlow/ (fetched 2026-12-08T03:41:01Z, noogle's nixpkgs master, not the pin this reference was generated from)

### closePropagationSlow

## lib.misc.closePropagationSlow

Docs pulled from | This Revision | 16 minutes ago

Deprecated

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
list: (uniqList { inputList = (innerClosePropagation [ ] list); })

```
