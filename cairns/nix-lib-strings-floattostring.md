+++
name = "nix-lib-strings-floattostring"
description = "lib.strings.floatToString -- Convert a float to a string, but emit a warning when precision is lost during the conversion Inputs `float` : 1\\."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-floattostring"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.floatToString

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2649` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/strings/floatToString/

Convert a float to a string, but emit a warning when precision is lost
during the conversion

# Inputs

`float`
: 1\. Function argument

# Type

```
floatToString :: Float -> String
```

# Examples
:::{.example}
## `lib.strings.floatToString` usage example

```nix
floatToString 0.000001
=> "0.000001"
floatToString 0.0000001
=> trace: warning: Imprecise conversion from float to string 0.000000
   "0.000000"
```

:::
