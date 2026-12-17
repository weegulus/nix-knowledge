+++
name = "nix-lib-strings-cmakeoptiontype"
description = "lib.strings.cmakeOptionType -- Create a `\"-D<feature>:<type>=<value>\"` string that can be passed to typical CMake invocations."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-cmakeoptiontype", "lib-cmakeoptiontype"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.cmakeOptionType

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2204` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.cmakeOptionType`

noogle: https://noogle.dev/f/lib/strings/cmakeOptionType/

Create a `"-D<feature>:<type>=<value>"` string that can be passed to typical
CMake invocations.

# Inputs

`type`
: The type of the feature to be set, as described in
  [the CMake set documentation](https://cmake.org/cmake/help/latest/command/set.html)
  the possible values (case insensitive) are:
  BOOL FILEPATH PATH STRING INTERNAL LIST

`feature`
: The feature to be set

`feature`
: The feature to be set

`value`
: The desired value

# Type

```
cmakeOptionType :: String -> String -> String -> String
```

# Examples
:::{.example}
## `lib.strings.cmakeOptionType` usage example

```nix
cmakeOptionType "string" "ENGINE" "sdl2"
=> "-DENGINE:STRING=sdl2"
```

:::
