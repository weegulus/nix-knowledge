+++
name = "nix-lib-modules-mkassert"
description = "lib.modules.mkAssert -- mkAssert lib.modules.mkAssert Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-mkassert", "lib-mkassert"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.mkAssert

source: https://noogle.dev/f/lib/modules/mkAssert/ (fetched 2026-12-08T03:43:13Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mkAssert`

### mkAssert

## lib.modules.mkAssert

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.mkAssert

### Implementation

The following is the current implementation of this function.

```
assertion: message: content:
    mkIf (if assertion then true else throw "\nFailed assertion: ${message}") content

```
