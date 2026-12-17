+++
name = "nix-lib-lists-singleton"
description = "lib.lists.singleton -- Create a list consisting of a single element."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-singleton", "lib-singleton"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.singleton

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:59` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.singleton`

noogle: https://noogle.dev/f/lib/lists/singleton/

Create a list consisting of a single element. `singleton x` is
sometimes more convenient with respect to indentation than `[x]`
when x spans multiple lines.

# Inputs

`x`

: 1\. Function argument

# Type

```
singleton :: a -> [a]
```

# Examples
:::{.example}
## `lib.lists.singleton` usage example

```nix
singleton "foo"
=> [ "foo" ]
```

:::
