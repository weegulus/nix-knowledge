+++
name = "nix-builtin-getattr"
description = "builtins.getAttr -- `getAttr` returns the attribute named *s* from *set*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-getattr", "lib-attrsets-getattr", "lib-getattr"]
related = ["nix-reference", "nix-lib-attrsets-getattr"]
status = "active"
verified = "2026-12-08"
+++

# builtins.getAttr

`builtins.getAttr s set` -- function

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

`getAttr` returns the attribute named *s* from *set*. Evaluation
aborts if the attribute doesn’t exist. This is a dynamic version of
the `.` operator, since *s* is an expression rather than an
identifier.

Has `O(log n)` time complexity, where `n` is number of attributes in the *set*.

## doc (lix 2.95.4)

`getAttr` returns the attribute named *s* from *set*. Evaluation
aborts if the attribute doesn’t exist. This is a dynamic version of
the `.` operator, since *s* is an expression rather than an
identifier.

## doc (nixsuper 2.35.0pre-b327961)

`getAttr` returns the attribute named *s* from *set*. Evaluation
aborts if the attribute doesn’t exist. This is a dynamic version of
the `.` operator, since *s* is an expression rather than an
identifier.

# Time Complexity

O(log n) where n = number of attributes in the set

## noogle

https://noogle.dev/f/builtins/getAttr/

aliases: `lib.attrsets.getAttr`, `lib.getAttr`
