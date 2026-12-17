+++
name = "nix-builtin-any"
description = "builtins.any -- Return `true` if the function *pred* returns `true` for at least one element of *list*, and `false` otherwise."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-any", "lib-any", "lib-lists-any"]
related = ["nix-reference", "nix-lib-lists-any"]
status = "active"
verified = "2026-12-08"
+++

# builtins.any

`builtins.any pred list` -- function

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

Return `true` if the function *pred* returns `true` for at least one
element of *list*, and `false` otherwise.
Short-circuits and does not evaluate elements that appear later in the list if `pred` evaluates to `true`.

## doc (lix 2.95.4)

Return `true` if the function *pred* returns `true` for at least one
element of *list*, and `false` otherwise.

## doc (nixsuper 2.35.0pre-b327961)

Return `true` if the function *pred* returns `true` for at least one
element of *list*, and `false` otherwise.

# Time Complexity

O(n * T_pred) where:

- n = `list` length
- T_pred = `pred` call evaluation time

returns early when `pred` returns `true`

## noogle

https://noogle.dev/f/builtins/any/

aliases: `lib.any`, `lib.lists.any`
