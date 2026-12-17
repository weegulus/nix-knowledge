+++
name = "nix-lib-strings-chartoint"
description = "lib.strings.charToInt -- Convert char to ascii value, must be in printable range Inputs `c` : 1\\."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-chartoint"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.charToInt

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1053` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/strings/charToInt/

Convert char to ascii value, must be in printable range

# Inputs

`c`
: 1\. Function argument

# Type

```
charToInt :: String -> Int
```

# Examples
:::{.example}
## `lib.strings.charToInt` usage example

```nix
charToInt "A"
=> 65
charToInt "("
=> 40
```

:::
