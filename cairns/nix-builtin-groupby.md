+++
name = "nix-builtin-groupby"
description = "builtins.groupBy -- Groups elements of *list* together by the string returned from the function *f* called on each element."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-groupby", "lib-groupby", "lib-lists-groupby"]
related = ["nix-reference", "nix-lib-lists-groupby"]
status = "active"
verified = "2026-12-08"
+++

# builtins.groupBy

`builtins.groupBy f list` -- function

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

Groups elements of *list* together by the string returned from the
function *f* called on each element. It returns an attribute set
where each attribute value contains the elements of *list* that are
mapped to the same corresponding attribute name returned by *f*.

For example,

```nix
builtins.groupBy (builtins.substring 0 1) ["foo" "bar" "baz"]
```

evaluates to

```nix
{ b = [ "bar" "baz" ]; f = [ "foo" ]; }
```

Has `O(n log n)` time complexity, where `n` is the size of the input *list*.

## doc (lix 2.95.4)

Groups elements of *list* together by the string returned from the
function *f* called on each element. It returns an attribute set
where each attribute value contains the elements of *list* that are
mapped to the same corresponding attribute name returned by *f*.

For example,

```nix
builtins.groupBy (builtins.substring 0 1) ["foo" "bar" "baz"]
```

evaluates to

```nix
{ b = [ "bar" "baz" ]; f = [ "foo" ]; }
```

## doc (lix 2.96.0)

Groups elements of *list* together by the string returned from the
function *f* called on each element. It returns an attribute set
where each attribute value contains the elements of *list* that are
mapped to the same corresponding attribute name returned by *f*.

For example,

```nix
builtins.groupBy (builtins.substring 0 1) ["foo" "bar" "baz"]
```

evaluates to

```nix
{ b = [ "bar" "baz" ]; f = [ "foo" ]; }
```

Makes `O(n)` calls to *f* and performs `O(n log n)` additional work, where `n`
is the size of the input *list*.

## doc (nixsuper 2.35.0pre-b327961)

Groups elements of *list* together by the string returned from the
function *f* called on each element. It returns an attribute set
where each attribute value contains the elements of *list* that are
mapped to the same corresponding attribute name returned by *f*.

For example,

```nix
builtins.groupBy (builtins.substring 0 1) ["foo" "bar" "baz"]
```

evaluates to

```nix
{ b = [ "bar" "baz" ]; f = [ "foo" ]; }
```

# Time Complexity

O(N * T_f + N * log k) where:

N = number of `list` elements
T_f = `f` call evaluation time
k = number of unique groups

## noogle

https://noogle.dev/f/builtins/groupBy/

aliases: `lib.groupBy`, `lib.lists.groupBy`
