+++
name = "nix-builtin-head"
description = "builtins.head -- Return the first element of a list; abort evaluation if the argument isn’t a list or is an empty list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-head", "lib-head", "lib-lists-head", "lib-strings-head"]
related = ["nix-reference", "nix-lib-strings-head"]
status = "active"
verified = "2026-12-08"
+++

# builtins.head

`builtins.head list` -- function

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

Return the first element of a list; abort evaluation if the argument
isn’t a list or is an empty list. You can test whether a list is
empty by comparing it with `[]`.

Has constant time complexity.

## doc (lix 2.95.4)

Return the first element of a list; abort evaluation if the argument
isn’t a list or is an empty list. You can test whether a list is
empty by comparing it with `[]`.

## doc (nixsuper 2.35.0pre-b327961)

Return the first element of a list; abort evaluation if the argument
isn’t a list or is an empty list. You can test whether a list is
empty by comparing it with `[]`.

# Time Complexity

O(1)

## noogle

https://noogle.dev/f/builtins/head/

aliases: `lib.head`, `lib.lists.head`, `lib.strings.head`
