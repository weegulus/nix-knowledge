+++
name = "nix-lib-lists-comparelists"
description = "lib.lists.compareLists -- Compare two lists element-by-element with a comparison function `cmp`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-comparelists", "lib-comparelists"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.compareLists

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1443` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.compareLists`

noogle: https://noogle.dev/f/lib/lists/compareLists/

Compare two lists element-by-element with a comparison function `cmp`.

List elements are compared pairwise in order by the provided comparison function `cmp`,
the first non-equal pair of elements determines the result.

:::{.note}
The `<` operator can also be used to compare lists using a boolean condition. (e.g. `[1 2] < [1 3]` is `true`).
See also [language operators](https://nix.dev/manual/nix/stable/language/operators#comparison) for more information.
:::

# Inputs

`cmp`

: The comparison function `a: b: ...` must return:
  - `0` if `a` and `b` are equal
  - `1` if `a` is greater than `b`
  - `-1` if `a` is less than `b`

  See [lib.compare](#function-library-lib.trivial.compare) for a an example implementation.

`a`

: The first list

`b`

: The second list

# Type

```
compareLists :: (a -> a -> Int) -> [a] -> [a] -> Int
```

# Examples
:::{.example}
## `lib.lists.compareLists` usage examples

```nix
compareLists lib.compare [] []
=> 0
compareLists lib.compare [] [ "a" ]
=> -1
compareLists lib.compare [ "a" ] []
=> 1
compareLists lib.compare [ "a" "b" ] [ "a" "c" ]
=> -1
```

:::
