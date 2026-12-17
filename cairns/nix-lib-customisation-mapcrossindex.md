+++
name = "nix-lib-customisation-mapcrossindex"
description = "lib.customisation.mapCrossIndex -- Takes a function and applies it pointwise to each field of a cross index."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-customisation-mapcrossindex", "lib-mapcrossindex"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.customisation.mapCrossIndex

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/customisation.nix:1027` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mapCrossIndex`

noogle: https://noogle.dev/f/lib/customisation/mapCrossIndex/

Takes a function and applies it pointwise to each field of a cross index.

A cross index (short for "Cross Platform Pair Index") is a 6-field structure
organizing values by cross-compilation platform relationships.

# Inputs

`f`
: Function to apply to each cross index value

`crossIndex`
: A cross index to transform

# Type

```
mapCrossIndex :: (a -> b) -> {
  buildBuild :: a;
  buildHost :: a;
  buildTarget :: a;
  hostHost :: a;
  hostTarget :: a;
  targetTarget :: a;
} -> {
  buildBuild :: b;
  buildHost :: b;
  buildTarget :: b;
  hostHost :: b;
  hostTarget :: b;
  targetTarget :: b;
}
```

# Examples

:::{.example}
## `lib.customisation.mapCrossIndex` usage example

```nix
mapCrossIndex (x: x * 10) { buildBuild = 1; buildHost = 2; ... }
=> { buildBuild = 10; buildHost = 20; ... }
```

```nix
# Extract a package from package sets
mapCrossIndex (pkgs: pkgs.hello) crossIndexedPackageSets
```
:::
