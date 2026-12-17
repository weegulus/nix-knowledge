+++
name = "nix-lib-trivial-showwarnings"
description = "lib.trivial.showWarnings -- showWarnings lib.trivial.showWarnings Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-showwarnings", "lib-showwarnings"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.showWarnings

source: https://noogle.dev/f/lib/trivial/showWarnings/ (fetched 2026-12-08T03:53:42Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.showWarnings`

### showWarnings

## lib.trivial.showWarnings

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.showWarnings

### Implementation

The following is the current implementation of this function.

```
warnings: res: foldr warn res warnings

```
