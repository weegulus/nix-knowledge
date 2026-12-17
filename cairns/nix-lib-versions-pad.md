+++
name = "nix-lib-versions-pad"
description = "lib.versions.pad -- Pad a version string with zeros to match the given number of components."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-versions-pad"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.versions.pad

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/versions.nix:177` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/versions/pad/

Pad a version string with zeros to match the given number of components.

# Inputs

`n`

: 1\. Function argument

`version`

: 2\. Function argument

# Type

```
pad :: Int -> String -> String
```

# Examples
:::{.example}
## `pad` usage example

```nix
pad 3 "1.2"
=> "1.2.0"
pad 3 "1.3-rc1"
=> "1.3.0-rc1"
pad 3 "1.2.3.4"
=> "1.2.3"
```

:::
