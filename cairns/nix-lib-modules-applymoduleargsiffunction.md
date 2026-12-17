+++
name = "nix-lib-modules-applymoduleargsiffunction"
description = "lib.modules.applyModuleArgsIfFunction -- TODO: remove, now unused Noogle detected Aliases - lib.applyModuleArgsIfFunction Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-applymoduleargsiffunction", "lib-applymoduleargsiffunction"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.applyModuleArgsIfFunction

source: https://noogle.dev/f/lib/modules/applyModuleArgsIfFunction/ (fetched 2026-12-08T03:42:37Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.applyModuleArgsIfFunction`

### applyModuleArgsIfFunction

## lib.modules.applyModuleArgsIfFunction

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

TODO: remove, now unused

##### Noogle detected

### Aliases

- lib.applyModuleArgsIfFunction

### Implementation

The following is the current implementation of this function.

```
applyModuleArgsIfFunction =
    key: f: args@{ config, ... }: if isFunction f then applyModuleArgs args key f else f;

```
