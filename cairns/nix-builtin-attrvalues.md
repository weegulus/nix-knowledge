+++
name = "nix-builtin-attrvalues"
description = "builtins.attrValues -- Return the values of the attributes in the set *set* in the order corresponding to the sorted attribute names."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-attrvalues", "lib-attrvalues", "lib-attrsets-attrvalues"]
related = ["nix-reference", "nix-lib-attrsets-attrvalues"]
status = "active"
verified = "2026-12-08"
+++

# builtins.attrValues

`builtins.attrValues set` -- function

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

Return the values of the attributes in the set *set* in the order
corresponding to the sorted attribute names.

Has `O(n log n)` time complexity, where `n` is number of attributes in the *set*.

## doc (lix 2.95.4)

Return the values of the attributes in the set *set* in the order
corresponding to the sorted attribute names.

## doc (lix 2.96.0)

Return the values of the attributes in the set *set* in the order
corresponding to the sorted attribute names.

Has `O(l n log n)` time complexity, where `n` is number of attributes in the *set* and `l` is the maximum attribute name length.

## doc (nixsuper 2.35.0pre-b327961)

Return the values of the attributes in the set *set* in the order
corresponding to the sorted attribute names.

# Time Complexity

- O(n log n), where:

n = number of attributes in the set

## noogle

https://noogle.dev/f/builtins/attrValues/

aliases: `lib.attrValues`, `lib.attrsets.attrValues`
