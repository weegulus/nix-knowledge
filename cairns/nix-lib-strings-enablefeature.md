+++
name = "nix-lib-strings-enablefeature"
description = "lib.strings.enableFeature -- Create an `\"--{enable,disable}-<feature>\"` string that can be passed to standard GNU Autoconf scripts."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-enablefeature", "lib-enablefeature"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.enableFeature

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2426` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.enableFeature`

noogle: https://noogle.dev/f/lib/strings/enableFeature/

Create an `"--{enable,disable}-<feature>"` string that can be passed to
standard GNU Autoconf scripts.

# Inputs

`flag`
: 1\. Function argument

`feature`
: 2\. Function argument

# Type

```
enableFeature :: Bool -> String -> String
```

# Examples
:::{.example}
## `lib.strings.enableFeature` usage example

```nix
enableFeature true "shared"
=> "--enable-shared"
enableFeature false "shared"
=> "--disable-shared"
```

:::
