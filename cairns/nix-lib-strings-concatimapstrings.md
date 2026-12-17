+++
name = "nix-lib-strings-concatimapstrings"
description = "lib.strings.concatImapStrings -- Like `concatMapStrings` except that the function `f` also gets the position as a parameter."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-concatimapstrings", "lib-concatimapstrings"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.concatImapStrings

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:177` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.concatImapStrings`

noogle: https://noogle.dev/f/lib/strings/concatImapStrings/

Like `concatMapStrings` except that the function `f` also gets the
position as a parameter.

# Inputs

`f`
: 1\. Function argument

`list`
: 2\. Function argument

# Type

```
concatImapStrings :: (Int -> a -> String) -> [a] -> String
```

# Examples
:::{.example}
## `lib.strings.concatImapStrings` usage example

```nix
concatImapStrings (pos: x: "${toString pos}-${x}") ["foo" "bar"]
=> "1-foo2-bar"
```

:::
