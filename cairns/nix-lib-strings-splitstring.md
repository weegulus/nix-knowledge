+++
name = "nix-lib-strings-splitstring"
description = "lib.strings.splitString -- Cut a string with a separator and produces a list of strings which were separated by this separator."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-splitstring", "lib-splitstring"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.splitString

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1792` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.splitString`

noogle: https://noogle.dev/f/lib/strings/splitString/

Cut a string with a separator and produces a list of strings which
were separated by this separator.

# Inputs

`sep`
: 1\. Function argument

`s`
: 2\. Function argument

# Type

```
splitString :: String -> String -> [String]
```

# Examples
:::{.example}
## `lib.strings.splitString` usage example

```nix
splitString "." "foo.bar.baz"
=> [ "foo" "bar" "baz" ]
splitString "/" "/usr/local/bin"
=> [ "" "usr" "local" "bin" ]
```

:::
