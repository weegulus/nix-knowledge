+++
name = "nix-lib-strings-concatstrings"
description = "lib.strings.concatStrings -- Concatenate a list of strings."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-concatstrings", "lib-concatstrings"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.concatStrings

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:116` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.concatStrings`

noogle: https://noogle.dev/f/lib/strings/concatStrings/

Concatenate a list of strings.

# Type

```
concatStrings :: [String] -> String
```

# Examples
:::{.example}
## `lib.strings.concatStrings` usage example

```nix
concatStrings ["foo" "bar"]
=> "foobar"
```

:::
