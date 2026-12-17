+++
name = "nix-lib-strings-isvalidposixname"
description = "lib.strings.isValidPosixName -- Test whether the given `name` is a valid POSIX shell variable name."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-isvalidposixname", "lib-isvalidposixname"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.isValidPosixName

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1325` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.isValidPosixName`

noogle: https://noogle.dev/f/lib/strings/isValidPosixName/

Test whether the given `name` is a valid POSIX shell variable name.

# Inputs

`name`
: 1\. Function argument

# Type

```
isValidPosixName :: String -> Bool
```

# Examples
:::{.example}
## `lib.strings.isValidPosixName` usage example

```nix
isValidPosixName "foo_bar000"
=> true
isValidPosixName "0-bad.jpg"
=> false
```

:::
