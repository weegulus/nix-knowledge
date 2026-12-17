+++
name = "nix-builtin-attrnames"
description = "builtins.attrNames -- Return the names of the attributes in the set *set* in an alphabetically sorted list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-attrnames", "lib-attrnames", "lib-attrsets-attrnames"]
related = ["nix-reference", "nix-lib-attrsets-attrnames"]
status = "active"
verified = "2026-12-08"
+++

# builtins.attrNames

`builtins.attrNames set` -- function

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

Return the names of the attributes in the set *set* in an
alphabetically sorted list. For instance, `builtins.attrNames { y
= 1; x = "foo"; }` evaluates to `[ "x" "y" ]`.

Has `O(n log n)` time complexity, where `n` is number of attributes in the *set*.

## doc (lix 2.95.4)

Return the names of the attributes in the set *set* in an
alphabetically sorted list. For instance, `builtins.attrNames { y
= 1; x = "foo"; }` evaluates to `[ "x" "y" ]`.

## doc (lix 2.96.0)

Return the names of the attributes in the set *set* in an
alphabetically sorted list. For instance, `builtins.attrNames { y
= 1; x = "foo"; }` evaluates to `[ "x" "y" ]`.

Has `O(l n log n)` time complexity, where `n` is number of attributes in the *set* and `l` is the maximum attribute name length.

## doc (nixsuper 2.35.0pre-b327961)

Return the names of the attributes in the set *set* in an
alphabetically sorted list. For instance, `builtins.attrNames { y
= 1; x = "foo"; }` evaluates to `[ "x" "y" ]`.

# Time Complexity

- O(n log n), where:

n = number of attributes in the set

## noogle

https://noogle.dev/f/builtins/attrNames/

aliases: `lib.attrNames`, `lib.attrsets.attrNames`
