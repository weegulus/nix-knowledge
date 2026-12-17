+++
name = "nix-lib-versions-patch"
description = "lib.versions.patch -- Get the patch version string from a string."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-versions-patch"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.versions.patch

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/versions.nix:112` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/versions/patch/

Get the patch version string from a string.

# Inputs

`v`

: 1\. Function argument

# Type

```
patch :: String -> String
```

# Examples
:::{.example}
## `patch` usage example

```nix
patch "1.2.3"
=> "3"
```

:::
