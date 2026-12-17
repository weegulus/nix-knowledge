+++
name = "nix-lib-modules-mkorder"
description = "lib.modules.mkOrder -- mkOrder lib.modules.mkOrder Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-mkorder", "lib-mkorder"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.mkOrder

source: https://noogle.dev/f/lib/modules/mkOrder/ (fetched 2026-12-08T03:43:30Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mkOrder`

### mkOrder

## lib.modules.mkOrder

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.mkOrder

### Implementation

The following is the current implementation of this function.

```
priority: content: {
    _type = "order";
    inherit priority content;
  }

```
