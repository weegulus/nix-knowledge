+++
name = "nix-lib-strings-withfeature"
description = "lib.strings.withFeature -- Create an `\"--{with,without}-<feature>\"` string that can be passed to standard GNU Autoconf scripts."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-withfeature", "lib-withfeature"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.withFeature

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2501` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.withFeature`

noogle: https://noogle.dev/f/lib/strings/withFeature/

Create an `"--{with,without}-<feature>"` string that can be passed to
standard GNU Autoconf scripts.

# Inputs

`flag`
: 1\. Function argument

`feature`
: 2\. Function argument

# Type

```
withFeature :: Bool -> String -> String
```

# Examples
:::{.example}
## `lib.strings.withFeature` usage example

```nix
withFeature true "shared"
=> "--with-shared"
withFeature false "shared"
=> "--without-shared"
```

:::
