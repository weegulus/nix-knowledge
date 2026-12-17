+++
name = "nix-builtin-all"
description = "builtins.all -- Return `true` if the function *pred* returns `true` for all elements of *list*, and `false` otherwise."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-all", "lib-all", "lib-lists-all"]
related = ["nix-reference", "nix-lib-lists-all"]
status = "active"
verified = "2026-12-08"
+++

# builtins.all

`builtins.all pred list` -- function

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4)

Return `true` if the function *pred* returns `true` for all elements
of *list*, and `false` otherwise.
Short-circuits and does not evaluate elements that appear later in the list if `pred` evaluates to `false`.

## doc (lix 2.95.4)

Return `true` if the function *pred* returns `true` for all elements
of *list*, and `false` otherwise.

## doc (nixsuper 2.35.0pre-b327961)

Return `true` if the function *pred* returns `true` for all elements
of *list*, and `false` otherwise.

# Time Complexity

O(n * T_f) where:

- n = list length
- T_f = predicate evaluation time

returns early when `pred` returns `false`

## noogle

https://noogle.dev/f/builtins/all/

aliases: `lib.all`, `lib.lists.all`
