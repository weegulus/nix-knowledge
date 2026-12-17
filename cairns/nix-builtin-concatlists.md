+++
name = "nix-builtin-concatlists"
description = "builtins.concatLists -- Concatenate a list of lists into a single list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-concatlists", "lib-concatlists", "lib-lists-concatlists"]
related = ["nix-reference", "nix-lib-lists-concatlists"]
status = "active"
verified = "2026-12-08"
+++

# builtins.concatLists

`builtins.concatLists lists` -- function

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

Concatenate a list of lists into a single list.

## doc (nixsuper 2.35.0pre-b327961)

Concatenate a list of lists into a single list.

# Time Complexity

O(N) where:

N = total number of elements across all lists

## noogle

https://noogle.dev/f/builtins/concatLists/

aliases: `lib.concatLists`, `lib.lists.concatLists`
