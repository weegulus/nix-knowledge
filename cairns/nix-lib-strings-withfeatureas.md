+++
name = "nix-lib-strings-withfeatureas"
description = "lib.strings.withFeatureAs -- Create an `\"--{with-<feature>=<value>,without-<feature>}\"` string that can be passed to standard GNU Autoconf scripts."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-withfeatureas", "lib-withfeatureas"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.withFeatureAs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2540` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.withFeatureAs`

noogle: https://noogle.dev/f/lib/strings/withFeatureAs/

Create an `"--{with-<feature>=<value>,without-<feature>}"` string that can be passed to
standard GNU Autoconf scripts.

# Inputs

`flag`
: 1\. Function argument

`feature`
: 2\. Function argument

`value`
: 3\. Function argument

# Type

```
withFeatureAs :: Bool -> String -> String -> String
```

# Examples
:::{.example}
## `lib.strings.withFeatureAs` usage example

```nix
withFeatureAs true "shared" "foo"
=> "--with-shared=foo"
withFeatureAs false "shared" (throw "ignored")
=> "--without-shared"
```

:::
