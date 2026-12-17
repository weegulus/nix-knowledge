+++
name = "nix-lib-versions-majorminor"
description = "lib.versions.majorMinor -- Get string of the first two parts (major and minor) of a version string."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-versions-majorminor"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.versions.majorMinor

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/versions.nix:141` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/versions/majorMinor/

Get string of the first two parts (major and minor)
of a version string.

# Inputs

`v`

: 1\. Function argument

# Type

```
majorMinor :: String -> String
```

# Examples
:::{.example}
## `majorMinor` usage example

```nix
majorMinor "1.2.3"
=> "1.2"
```

:::
