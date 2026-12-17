+++
name = "nix-builtin-elem"
description = "builtins.elem -- Return `true` if a value equal to *x* occurs in the list *xs*, and `false` otherwise."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-elem", "lib-elem", "lib-lists-elem", "lib-strings-elem"]
related = ["nix-reference", "nix-lib-strings-elem"]
status = "active"
verified = "2026-12-08"
+++

# builtins.elem

`builtins.elem x xs` -- function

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

Return `true` if a value equal to *x* occurs in the list *xs*, and
`false` otherwise.
Short-circuits and does not evaluate elements that occur in the list after the first match.

## doc (lix 2.95.4)

Return `true` if a value equal to *x* occurs in the list *xs*, and
`false` otherwise.

## doc (nixsuper 2.35.0pre-b327961)

Return `true` if a value equal to *x* occurs in the list *xs*, and
`false` otherwise.

# Time Complexity

O(n * T) (worst case) where:

n = list length
T = time to compare two elements

returns early if the elements is found

## noogle

https://noogle.dev/f/builtins/elem/

aliases: `lib.elem`, `lib.lists.elem`, `lib.strings.elem`
