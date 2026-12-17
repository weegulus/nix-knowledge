+++
name = "nix-builtin-concatmap"
description = "builtins.concatMap -- This function is equivalent to `builtins.concatLists (map f list)` but is more efficient."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-concatmap", "lib-concatmap", "lib-lists-concatmap", "lib-strings-concatmap"]
related = ["nix-reference", "nix-lib-lists-concatmap"]
status = "active"
verified = "2026-12-08"
+++

# builtins.concatMap

`builtins.concatMap f list` -- function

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4)

This function is equivalent to `builtins.concatLists (map f list)`
but is more efficient.

## doc (nixsuper 2.35.0pre-b327961)

This function is equivalent to `builtins.concatLists (map f list)`
but is more efficient.

# Time Complexity

O(k * T_f + N) where:

k = length of input list
T_f = time to call `f` on an element
N = total number of elements returned by `f` calls

## noogle

https://noogle.dev/f/builtins/concatMap/

aliases: `lib.concatMap`, `lib.lists.concatMap`, `lib.strings.concatMap`
