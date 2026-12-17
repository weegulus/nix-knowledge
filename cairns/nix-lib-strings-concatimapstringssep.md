+++
name = "nix-lib-strings-concatimapstringssep"
description = "lib.strings.concatImapStringsSep -- Same as `concatMapStringsSep`, but the mapping function additionally receives the position of its argument."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-concatimapstringssep", "lib-concatimapstringssep"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.concatImapStringsSep

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:318` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.concatImapStringsSep`

noogle: https://noogle.dev/f/lib/strings/concatImapStringsSep/

Same as `concatMapStringsSep`, but the mapping function
additionally receives the position of its argument.

# Inputs

`sep`
: Separator to add between elements

`f`
: Function that receives elements and their positions

`list`
: List of input strings

# Type

```
concatIMapStringsSep :: String -> (Int -> a -> String) -> [a] -> String
```

# Examples
:::{.example}
## `lib.strings.concatImapStringsSep` usage example

```nix
concatImapStringsSep "-" (pos: x: toString (x / pos)) [ 6 6 6 ]
=> "6-3-2"
```

:::
