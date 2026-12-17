+++
name = "nix-lib-modules-mkaliasandwrapdefinitions"
description = "lib.modules.mkAliasAndWrapDefinitions -- mkAliasAndWrapDefinitions lib.modules.mkAliasAndWrapDefinitions Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-mkaliasandwrapdefinitions", "lib-mkaliasandwrapdefinitions"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.mkAliasAndWrapDefinitions

source: https://noogle.dev/f/lib/modules/mkAliasAndWrapDefinitions/ (fetched 2026-12-08T03:43:05Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mkAliasAndWrapDefinitions`

### mkAliasAndWrapDefinitions

## lib.modules.mkAliasAndWrapDefinitions

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.mkAliasAndWrapDefinitions

### Implementation

The following is the current implementation of this function.

```
wrap: option: mkIf option.isDefined (wrap (mkMerge option.definitions))

```
