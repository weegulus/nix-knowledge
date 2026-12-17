+++
name = "nix-lib-customisation-renamecrossindexto"
description = "lib.customisation.renameCrossIndexTo -- Adds a prefix to the attribute names of a cross index."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-customisation-renamecrossindexto", "lib-renamecrossindexto"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.customisation.renameCrossIndexTo

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/customisation.nix:968` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.renameCrossIndexTo`

noogle: https://noogle.dev/f/lib/customisation/renameCrossIndexTo/

Adds a prefix to the attribute names of a cross index.

A cross index (short for "Cross Platform Pair Index") is a 6-field structure
organizing values by cross-compilation platform relationships.

# Inputs

`prefix`
: The prefix to add to cross index attribute names

`crossIndex`
: A cross index to be prefixed

# Type

```
renameCrossIndexTo :: String -> AttrSet -> AttrSet
```

# Examples

:::{.example}
## `lib.customisation.renameCrossIndexTo` usage example

```nix
renameCrossIndexTo "self" { buildBuild = ...; buildHost = ...; ... }
=> { selfBuildBuild = ...; selfBuildHost = ...; ... }
```
:::
