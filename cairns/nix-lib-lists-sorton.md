+++
name = "nix-lib-lists-sorton"
description = "lib.lists.sortOn -- Sort a list based on the default comparison of a derived property `b`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-sorton", "lib-sorton"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.sortOn

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1373` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.sortOn`

noogle: https://noogle.dev/f/lib/lists/sortOn/

Sort a list based on the default comparison of a derived property `b`.

The items are returned in `b`-increasing order.

**Performance**:

The passed function `f` is only evaluated once per item,
unlike an unprepared [`sort`](#function-library-lib.lists.sort) using
`f p < f q`.

**Laws**:
```nix
sortOn f == sort (p: q: f p < f q)
```

# Inputs

`f`

: 1\. Function argument

`list`

: 2\. Function argument

# Type

```
sortOn :: (a -> b) -> [a] -> [a], for comparable b
```

# Examples
:::{.example}
## `lib.lists.sortOn` usage example

```nix
sortOn stringLength [ "aa" "b" "cccc" ]
=> [ "b" "aa" "cccc" ]
```

:::
