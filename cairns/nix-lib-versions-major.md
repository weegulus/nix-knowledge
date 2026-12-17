+++
name = "nix-lib-versions-major"
description = "lib.versions.major -- Get the major version string from a string."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-versions-major"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.versions.major

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/versions.nix:56` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/versions/major/

Get the major version string from a string.

# Inputs

`v`

: 1\. Function argument

# Type

```
major :: String -> String
```

# Examples
:::{.example}
## `major` usage example

```nix
major "1.2.3"
=> "1"
```

:::
