+++
name = "nix-builtin-map"
description = "builtins.map -- Apply the function *f* to each element in the list *list*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-map", "lib-lists-map", "lib-map"]
related = ["nix-reference", "nix-lib-lists-map"]
status = "active"
verified = "2026-12-08"
+++

# builtins.map

`builtins.map f list` -- function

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

Apply the function *f* to each element in the list *list*. For
example,

```nix
map (x: "foo" + x) [ "bar" "bla" "abc" ]
```

evaluates to `[ "foobar" "foobla" "fooabc" ]`.

Has `O(n)` time complexity, where `n` is the size of the *list*.
Note that no calls to *f* are performed by the builtin, but *f* itself is evaluated and its type is checked eagerly.
The function *f* is called on demand when a resulting list element is evaluated.

## doc (lix 2.95.4)

Apply the function *f* to each element in the list *list*. For
example,

```nix
map (x: "foo" + x) [ "bar" "bla" "abc" ]
```

evaluates to `[ "foobar" "foobla" "fooabc" ]`.

## doc (nixsuper 2.35.0pre-b327961)

Apply the function *f* to each element in the list *list*. For
example,

```nix
map (x: "foo" + x) [ "bar" "bla" "abc" ]
```

evaluates to `[ "foobar" "foobla" "fooabc" ]`.

# Time Complexity

O(n) where:

n = list length

Calls to `f` are performed afterwards when needed.

## noogle

https://noogle.dev/f/builtins/map/

aliases: `lib.lists.map`, `lib.map`
