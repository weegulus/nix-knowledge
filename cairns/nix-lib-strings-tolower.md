+++
name = "nix-lib-strings-tolower"
description = "lib.strings.toLower -- Converts an ASCII string `s` to lower-case."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-tolower", "lib-tolower"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.toLower

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1581` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.toLower`

noogle: https://noogle.dev/f/lib/strings/toLower/

Converts an ASCII string `s` to lower-case.

# Inputs

`s`
: The string to convert to lower-case.

# Type

```
toLower :: String -> String
```

# Examples
:::{.example}
## `lib.strings.toLower` usage example

```nix
toLower "HOME"
=> "home"
```

:::
