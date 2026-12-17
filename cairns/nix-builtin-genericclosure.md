+++
name = "nix-builtin-genericclosure"
description = "builtins.genericClosure -- `builtins.genericClosure` iteratively computes the transitive closure over an arbitrary relation defined by a function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-genericclosure", "lib-genericclosure", "lib-trivial-genericclosure"]
related = ["nix-reference", "nix-lib-trivial-genericclosure"]
status = "active"
verified = "2026-12-08"
+++

# builtins.genericClosure

`builtins.genericClosure attrset` -- function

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

`builtins.genericClosure` iteratively computes the transitive closure over an arbitrary relation defined by a function.

It takes *attrset* with two attributes named `startSet` and `operator`, and returns a list of attribute sets:

- `startSet`:
  The initial list of attribute sets.

- `operator`:
  A function that takes an attribute set and returns a list of attribute sets.
  It defines how each item in the current set is processed and expanded into more items.

Each attribute set in the list `startSet` and the list returned by `operator` must have an attribute `key`, which must support equality comparison.
The value of `key` can be one of the following types:

- [Int](https://nix.dev/manual/nix/latest/language/types.html#type-int)
- [Float](https://nix.dev/manual/nix/latest/language/types.html#type-float)
- [Boolean](https://nix.dev/manual/nix/latest/language/types.html#type-bool)
- [String](https://nix.dev/manual/nix/latest/language/types.html#type-string)
- [Path](https://nix.dev/manual/nix/latest/language/types.html#type-path)
- [List](https://nix.dev/manual/nix/latest/language/types.html#type-list)

The result is produced by calling the `operator` on each `item` that has not been called yet, including newly added items, until no new items are added.
Items are compared by their `key` attribute.

Common usages are:

- Generating unique collections of items, such as dependency graphs.
- Traversing through structures that may contain cycles or loops.
- Processing data structures with complex internal relationships.

> **Example**
>
> ```nix
> builtins.genericClosure {
>   startSet = [ {key = 5;} ];
>   operator = item: [{
>     key = if (item.key / 2 ) * 2 == item.key
>          then item.key / 2
>          else 3 * item.key + 1;
>   }];
> }
> ```
>
> evaluates to
>
> ```nix
> [ { key = 5; } { key = 16; } { key = 8; } { key = 4; } { key = 2; } { key = 1; } ]
> ```

## doc (lix 2.95.4, lix 2.96.0)

Take an *attrset* with values named `startSet` and `operator` in order to
return a *list of attrsets* by starting with the `startSet` and recursively
applying the `operator` function to each `item`. The *attrsets* in the
`startSet` and the *attrsets* produced by `operator` must contain a value
named `key` which is comparable. The result is produced by calling `operator`
for each `item` with a value for `key` that has not been called yet including
newly produced `item`s. The function terminates when no new `item`s are
produced. The resulting *list of attrsets* contains only *attrsets* with a
unique key. For example,

```
builtins.genericClosure {
  startSet = [ {key = 5;} ];
  operator = item: [{
    key = if (item.key / 2 ) * 2 == item.key
         then item.key / 2
         else 3 * item.key + 1;
  }];
}
```
evaluates to
```
[ { key = 5; } { key = 16; } { key = 8; } { key = 4; } { key = 2; } { key = 1; } ]
```

## noogle

https://noogle.dev/f/builtins/genericClosure/

aliases: `lib.genericClosure`, `lib.trivial.genericClosure`
