+++
name = "nix-builtin-zipattrswith"
description = "builtins.zipAttrsWith -- Transpose a list of attribute sets into an attribute set of lists, then apply `mapAttrs`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-zipattrswith", "lib-attrsets-zipattrswith", "lib-zipattrswith"]
related = ["nix-reference", "nix-lib-attrsets-zipattrswith"]
status = "active"
verified = "2026-12-08"
+++

# builtins.zipAttrsWith

`builtins.zipAttrsWith f list` -- function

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

Transpose a list of attribute sets into an attribute set of lists,
then apply `mapAttrs`.

`f` receives two arguments: the attribute name and a non-empty
list of all values encountered for that attribute name.

The result is an attribute set where the attribute names are the
union of the attribute names in each element of `list`. The attribute
values are the return values of `f`.

```nix
builtins.zipAttrsWith
  (name: values: { inherit name values; })
  [ { a = "x"; } { a = "y"; b = "z"; } ]
```

evaluates to

```
{
  a = { name = "a"; values = [ "x" "y" ]; };
  b = { name = "b"; values = [ "z" ]; };
}
```

Has `O(n log n)` time complexity, where `n` is the number of attributes across all sets.

## doc (lix 2.95.4)

Transpose a list of attribute sets into an attribute set of lists,
then apply `mapAttrs`.

`f` receives two arguments: the attribute name and a non-empty
list of all values encountered for that attribute name.

The result is an attribute set where the attribute names are the
union of the attribute names in each element of `list`. The attribute
values are the return values of `f`.

```nix
builtins.zipAttrsWith
  (name: values: { inherit name values; })
  [ { a = "x"; } { a = "y"; b = "z"; } ]
```

evaluates to

```
{
  a = { name = "a"; values = [ "x" "y" ]; };
  b = { name = "b"; values = [ "z" ]; };
}
```

## doc (nixsuper 2.35.0pre-b327961)

Transpose a list of attribute sets into an attribute set of lists,
then apply `mapAttrs`.

`f` receives two arguments: the attribute name and a non-empty
list of all values encountered for that attribute name.

The result is an attribute set where the attribute names are the
union of the attribute names in each element of `list`. The attribute
values are the return values of `f`.

```nix
builtins.zipAttrsWith
  (name: values: { inherit name values; })
  [ { a = "x"; } { a = "y"; b = "z"; } ]
```

evaluates to

```
{
  a = { name = "a"; values = [ "x" "y" ]; };
  b = { name = "b"; values = [ "z" ]; };
}
```

# Time Complexity

O(N * log k) where:

N = total attributes across all sets
k = number of unique keys across all sets

## noogle

https://noogle.dev/f/builtins/zipAttrsWith/

aliases: `lib.attrsets.zipAttrsWith`, `lib.zipAttrsWith`
