+++
name = "nix-lib-meta-availableon"
description = "lib.meta.availableOn -- Check if a package is available on a given platform."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-meta-availableon"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.meta.availableOn

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/meta.nix:366` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/meta/availableOn/

Check if a package is available on a given platform.

A package is available on a platform if both

1. One of `meta.platforms` pattern matches the given
    platform, or `meta.platforms` is not present.

2. None of `meta.badPlatforms` pattern matches the given platform.

# Inputs

`platform`

: 1\. Function argument

`pkg`

: 2\. Function argument

# Examples
:::{.example}
## `lib.meta.availableOn` usage example

```nix
lib.meta.availableOn { system = "aarch64-darwin"; } pkg.zsh
=> true
```

:::
