+++
name = "nix-lib-meta-platformmatch"
description = "lib.meta.platformMatch -- Check to see if a platform is matched by the given `meta.platforms` element."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-meta-platformmatch"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.meta.platformMatch

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/meta.nix:316` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/meta/platformMatch/

Check to see if a platform is matched by the given `meta.platforms`
element.

A `meta.platform` pattern is either

1. (legacy) a system string.

2. (modern) a pattern for the entire platform structure (see `lib.systems.inspect.platformPatterns`).

3. (modern) a pattern for the platform `parsed` field (see `lib.systems.inspect.patterns`).

We can inject these into a pattern for the whole of a structured platform,
and then match that.

# Inputs

`platform`

: 1\. Function argument

`elem`

: 2\. Function argument

# Examples
:::{.example}
## `lib.meta.platformMatch` usage example

```nix
lib.meta.platformMatch { system = "aarch64-darwin"; } "aarch64-darwin"
=> true
```

:::
