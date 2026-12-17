+++
name = "nix-builtin-hasattr"
description = "builtins.hasAttr -- `hasAttr` returns `true` if *set* has an attribute named *s*, and `false` otherwise."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-hasattr", "lib-attrsets-hasattr", "lib-hasattr"]
related = ["nix-reference", "nix-lib-attrsets-hasattr"]
status = "active"
verified = "2026-12-08"
+++

# builtins.hasAttr

`builtins.hasAttr s set` -- function

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## doc (nix 2.35.6+jobserver (live), determinate 3.24.5-main.59ec5e4, lix 2.96.0)

`hasAttr` returns `true` if *set* has an attribute named *s*, and
`false` otherwise. This is a dynamic version of the `?` operator,
since *s* is an expression rather than an identifier.

Has `O(log n)` time complexity, where `n` is number of attributes in the *set*.

## doc (nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4)

`hasAttr` returns `true` if *set* has an attribute named *s*, and `false` if it does not.
This is a dynamic version of the `?` operator, since *s* is an expression rather than an identifier.

Unlike the `?` operator, however, *s* cannot refer to a nested attribute set.
Also unlike the `?` operator, if *s* is not a string or *set* is not an attribute set, evaluation is aborted.

Has `O(log n)` time complexity, where `n` is number of attributes in the *set*.

## doc (lix 2.95.4)

`hasAttr` returns `true` if *set* has an attribute named *s*, and
`false` otherwise. This is a dynamic version of the `?` operator,
since *s* is an expression rather than an identifier.

## doc (nixsuper 2.35.0pre-b327961)

`hasAttr` returns `true` if *set* has an attribute named *s*, and
`false` otherwise. This is a dynamic version of the `?` operator,
since *s* is an expression rather than an identifier.

# Time Complexity

O(log n) where n = number of attributes in the set

## noogle

https://noogle.dev/f/builtins/hasAttr/

aliases: `lib.attrsets.hasAttr`, `lib.hasAttr`
