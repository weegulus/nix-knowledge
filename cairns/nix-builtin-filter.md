+++
name = "nix-builtin-filter"
description = "builtins.filter -- Return a list consisting of the elements of *list* for which the function *f* returns `true`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-filter", "lib-filter", "lib-lists-filter", "lib-strings-filter"]
related = ["nix-reference", "nix-lib-strings-filter"]
status = "active"
verified = "2026-12-08"
+++

# builtins.filter

`builtins.filter f list` -- function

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4)

Return a list consisting of the elements of *list* for which the
function *f* returns `true`.
Has linear time complexity in the size of the input *list*.

## doc (lix 2.95.4)

Return a list consisting of the elements of *list* for which the
function *f* returns `true`.

## doc (lix 2.96.0)

Return a list consisting of the elements of *list* for which the
function *f* returns `true`.

Makes `O(n)` calls to *f*, where `n` is the size of the input *list*.

## doc (nixsuper 2.35.0pre-b327961)

Return a list consisting of the elements of *list* for which the
function *f* returns `true`.

# Time Complexity

O(n * T_f) (eager; predicate is forced) where:

n = list length
T_f = predicate evaluation time

## noogle

https://noogle.dev/f/builtins/filter/

aliases: `lib.filter`, `lib.lists.filter`, `lib.strings.filter`
