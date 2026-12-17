+++
name = "nix-lib-versions-minor"
description = "lib.versions.minor -- Get the minor version string from a string."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-versions-minor"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.versions.minor

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/versions.nix:84` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/versions/minor/

Get the minor version string from a string.

# Inputs

`v`

: 1\. Function argument

# Type

```
minor :: String -> String
```

# Examples
:::{.example}
## `minor` usage example

```nix
minor "1.2.3"
=> "2"
```

:::
