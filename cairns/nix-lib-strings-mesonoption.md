+++
name = "nix-lib-strings-mesonoption"
description = "lib.strings.mesonOption -- Create a `\"-D<feature>=<value>\"` string that can be passed to typical Meson invocations."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-mesonoption", "lib-mesonoption"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.mesonOption

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2317` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mesonOption`

noogle: https://noogle.dev/f/lib/strings/mesonOption/

Create a `"-D<feature>=<value>"` string that can be passed to typical Meson
invocations.

# Inputs

`feature`
: The feature to be set

`value`
: The desired value

# Type

```
mesonOption :: String -> String -> String
```

# Examples
:::{.example}
## `lib.strings.mesonOption` usage example

```nix
mesonOption "engine" "opengl"
=> "-Dengine=opengl"
```

:::
