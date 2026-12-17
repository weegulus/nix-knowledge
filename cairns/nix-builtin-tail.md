+++
name = "nix-builtin-tail"
description = "builtins.tail -- Return the list without its first item; abort evaluation if the argument isn’t a list or is an empty list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-tail", "lib-lists-tail", "lib-strings-tail", "lib-tail"]
related = ["nix-reference", "nix-lib-strings-tail"]
status = "active"
verified = "2026-12-08"
+++

# builtins.tail

`builtins.tail list` -- function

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

Return the list without its first item; abort evaluation if
the argument isn’t a list or is an empty list.

> **Warning**
>
> This function should generally be avoided since it's inefficient:
> unlike Haskell's `tail`, it takes O(n) time, so recursing over a
> list by repeatedly calling `tail` takes O(n^2) time.

## doc (lix 2.95.4, lix 2.96.0)

Return the second to last elements of a list; abort evaluation if
the argument isn’t a list or is an empty list.

> **Warning**
>
> This function should generally be avoided since it's inefficient:
> unlike Haskell's `tail`, it takes O(n) time, so recursing over a
> list by repeatedly calling `tail` takes O(n^2) time.

## doc (nixsuper 2.35.0pre-b327961)

Return the list without its first item; abort evaluation if
the argument isn’t a list or is an empty list.

> **Warning**
>
> This function should generally be avoided since it's inefficient:
> unlike Haskell's `tail`, it takes O(n) time, so recursing over a
> list by repeatedly calling `tail` takes O(n^2) time.

# Time Complexity

O(n) where n = list length (copies n-1 elements)

## noogle

https://noogle.dev/f/builtins/tail/

aliases: `lib.lists.tail`, `lib.strings.tail`, `lib.tail`
