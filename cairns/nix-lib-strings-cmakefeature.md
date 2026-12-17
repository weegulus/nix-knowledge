+++
name = "nix-lib-strings-cmakefeature"
description = "lib.strings.cmakeFeature -- Create a `\"-D<feature>:STRING=<value>\"` string that can be passed to typical CMake invocations."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-cmakefeature", "lib-cmakefeature"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.cmakeFeature

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2286` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.cmakeFeature`

noogle: https://noogle.dev/f/lib/strings/cmakeFeature/

Create a `"-D<feature>:STRING=<value>"` string that can be passed to typical
CMake invocations.
This is the most typical usage, so it deserves a special case.

# Inputs

`feature`
: The feature to be set

`value`
: The desired value

# Type

```
cmakeFeature :: String -> String -> String
```

# Examples
:::{.example}
## `lib.strings.cmakeFeature` usage example

```nix
cmakeFeature "MODULES" "badblock"
=> "-DMODULES:STRING=badblock"
```

:::
