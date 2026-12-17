+++
name = "nix-lib-strings-mesonbool"
description = "lib.strings.mesonBool -- Create a `\"-D<condition>={true,false}\"` string that can be passed to typical Meson invocations."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-mesonbool", "lib-mesonbool"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.mesonBool

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2354` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mesonBool`

noogle: https://noogle.dev/f/lib/strings/mesonBool/

Create a `"-D<condition>={true,false}"` string that can be passed to typical
Meson invocations.

# Inputs

`condition`
: The condition to be made true or false

`flag`
: The controlling flag of the condition

# Type

```
mesonBool :: String -> Bool -> String
```

# Examples
:::{.example}
## `lib.strings.mesonBool` usage example

```nix
mesonBool "hardened" true
=> "-Dhardened=true"
mesonBool "static" false
=> "-Dstatic=false"
```

:::
