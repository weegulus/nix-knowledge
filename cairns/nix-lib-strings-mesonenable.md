+++
name = "nix-lib-strings-mesonenable"
description = "lib.strings.mesonEnable -- Create a `\"-D<feature>={enabled,disabled}\"` string that can be passed to typical Meson invocations."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-mesonenable", "lib-mesonenable"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.mesonEnable

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2390` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mesonEnable`

noogle: https://noogle.dev/f/lib/strings/mesonEnable/

Create a `"-D<feature>={enabled,disabled}"` string that can be passed to
typical Meson invocations.

# Inputs

`feature`
: The feature to be enabled or disabled

`flag`
: The controlling flag

# Type

```
mesonEnable :: String -> Bool -> String
```

# Examples
:::{.example}
## `lib.strings.mesonEnable` usage example

```nix
mesonEnable "docs" true
=> "-Ddocs=enabled"
mesonEnable "savage" false
=> "-Dsavage=disabled"
```

:::
