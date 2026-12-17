+++
name = "nix-lib-sources-cancleansource"
description = "lib.sources.canCleanSource -- canCleanSource lib.sources.canCleanSource Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-sources-cancleansource", "lib-cancleansource"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.sources.canCleanSource

source: https://noogle.dev/f/lib/sources/canCleanSource/ (fetched 2026-12-08T03:46:09Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.canCleanSource`

### canCleanSource

## lib.sources.canCleanSource

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.canCleanSource

### Implementation

The following is the current implementation of this function.

```
src: src ? _isLibCleanSourceWith || !(pathHasContext (toString src))

```
