+++
name = "nix-lib-modules-mkdefinition"
description = "lib.modules.mkDefinition -- Returns a definition with file location information."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-mkdefinition", "lib-mkdefinition"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.mkDefinition

source: https://noogle.dev/f/lib/modules/mkDefinition/ (fetched 2026-12-08T03:43:18Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mkDefinition`

### mkDefinition

## lib.modules.mkDefinition

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Returns a definition with file location information.

##### Noogle detected

### Aliases

- lib.mkDefinition

### Implementation

The following is the current implementation of this function.

```
mkDefinition = args@{ file, value, ... }: args // { _type = "definition"; };

```
