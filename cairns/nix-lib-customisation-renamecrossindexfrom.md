+++
name = "nix-lib-customisation-renamecrossindexfrom"
description = "lib.customisation.renameCrossIndexFrom -- Removes a prefix from the attribute names of a cross index."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-customisation-renamecrossindexfrom", "lib-renamecrossindexfrom"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.customisation.renameCrossIndexFrom

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/customisation.nix:928` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.renameCrossIndexFrom`

noogle: https://noogle.dev/f/lib/customisation/renameCrossIndexFrom/

Removes a prefix from the attribute names of a cross index.

A cross index (short for "Cross Platform Pair Index") is a 6-field structure
organizing values by cross-compilation platform relationships.

# Inputs

`prefix`
: The prefix to remove from cross index attribute names

`crossIndex`
: A cross index with prefixed names

# Type

```
renameCrossIndexFrom :: String -> AttrSet -> AttrSet
```

# Examples

:::{.example}
## `lib.customisation.renameCrossIndexFrom` usage example

```nix
renameCrossIndexFrom "pkgs" { pkgsBuildBuild = ...; pkgsBuildHost = ...; ... }
=> { buildBuild = ...; buildHost = ...; ... }
```
:::
