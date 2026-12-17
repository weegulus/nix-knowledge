+++
name = "nix-lib-lists-optional"
description = "lib.lists.optional -- Return a singleton list or an empty list, depending on a boolean value."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-optional", "lib-optional"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.optional

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:801` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.optional`

noogle: https://noogle.dev/f/lib/lists/optional/

Return a singleton list or an empty list, depending on a boolean
value.  Useful when building lists with optional elements
(e.g. `++ optional (system == "i686-linux") firefox`).

# Inputs

`cond`

: 1\. Function argument

`elem`

: 2\. Function argument

# Type

```
optional :: Bool -> a -> [a]
```

# Examples
:::{.example}
## `lib.lists.optional` usage example

```nix
optional true "foo"
=> [ "foo" ]
optional false "foo"
=> [ ]
```

:::
