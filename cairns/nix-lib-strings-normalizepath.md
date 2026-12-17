+++
name = "nix-lib-strings-normalizepath"
description = "lib.strings.normalizePath -- Normalize path, removing extraneous /s Inputs `s` : 1\\."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-normalizepath"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.normalizePath

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:766` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/strings/normalizePath/

Normalize path, removing extraneous /s

# Inputs

`s`
: 1\. Function argument

# Type

```
normalizePath :: String -> String
```

# Examples
:::{.example}
## `lib.strings.normalizePath` usage example

```nix
normalizePath "/a//b///c/"
=> "/a/b/c/"
```

:::
