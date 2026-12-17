+++
name = "nix-builtin-intersectattrs"
description = "builtins.intersectAttrs -- Return a set consisting of the attributes in the set *e2* which have the same name as some attribute in *e1*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-intersectattrs", "lib-attrsets-intersectattrs", "lib-intersectattrs"]
related = ["nix-reference", "nix-lib-attrsets-intersectattrs"]
status = "active"
verified = "2026-12-08"
+++

# builtins.intersectAttrs

`builtins.intersectAttrs e1 e2` -- function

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

Return a set consisting of the attributes in the set *e2* which have the
same name as some attribute in *e1*.

Has `O(n log m)` time complexity, where `n` and `m` are the sizes of the smallest and largest set respectively.

## doc (lix 2.95.4, lix 2.96.0)

Return a set consisting of the attributes in the set *e2* which have the
same name as some attribute in *e1*.

Performs in O(*n* log *m*) where *n* is the size of the smaller set and *m* the larger set's size.

## doc (nixsuper 2.35.0pre-b327961)

Return a set consisting of the attributes in the set *e2* which have the
same name as some attribute in *e1*.

# Time Complexity

O(n * log m) where:

n = number of attributes in the smaller set
m = number of attributes in the larger set

## noogle

https://noogle.dev/f/builtins/intersectAttrs/

aliases: `lib.attrsets.intersectAttrs`, `lib.intersectAttrs`
