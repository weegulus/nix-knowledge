+++
name = "nix-lib-strings-enablefeatureas"
description = "lib.strings.enableFeatureAs -- Create an `\"--{enable-<feature>=<value>,disable-<feature>}\"` string that can be passed to standard GNU Autoconf scripts."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-enablefeatureas", "lib-enablefeatureas"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.enableFeatureAs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2466` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.enableFeatureAs`

noogle: https://noogle.dev/f/lib/strings/enableFeatureAs/

Create an `"--{enable-<feature>=<value>,disable-<feature>}"` string that
can be passed to standard GNU Autoconf scripts.

# Inputs

`flag`
: 1\. Function argument

`feature`
: 2\. Function argument

`value`
: 3\. Function argument

# Type

```
enableFeatureAs :: Bool -> String -> String -> String
```

# Examples
:::{.example}
## `lib.strings.enableFeatureAs` usage example

```nix
enableFeatureAs true "shared" "foo"
=> "--enable-shared=foo"
enableFeatureAs false "shared" (throw "ignored")
=> "--disable-shared"
```

:::
