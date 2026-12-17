+++
name = "nix-lib-modules-mkaliasdefinitions"
description = "lib.modules.mkAliasDefinitions -- mkAliasDefinitions lib.modules.mkAliasDefinitions Docs pulled from | This Revision | 16 minutes ago Applied 1 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-mkaliasdefinitions", "lib-mkaliasdefinitions"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.mkAliasDefinitions

source: https://noogle.dev/f/lib/modules/mkAliasDefinitions/ (fetched 2026-12-08T03:43:08Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mkAliasDefinitions`

### mkAliasDefinitions

## lib.modules.mkAliasDefinitions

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

### Aliases

- lib.mkAliasDefinitions

### Implementation

The following is the current implementation of this function.

```
option: mkIf option.isDefined (wrap (mkMerge option.definitions))

```
