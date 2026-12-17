+++
name = "nix-builtin-foldl-prime"
description = "builtins.foldl' -- Reduce a list by applying a binary operator, from left to right, e.g."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-foldl-prime"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.foldl'

`builtins.foldl' op nul list` -- function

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

Reduce a list by applying a binary operator, from left to right,
e.g.
```nix
foldl' op nul [ x0 x1 x2 ]
  =
    let
      strictly = f: a: builtins.seq a (f a);
      y0 = op nul x0;
      y1 = strictly op y0 x1;
      y2 = strictly op y1 x2;
    in
      y2

  # and, ignoring strictness/laziness
  ==
    op (op (op nul x0) x1) x2
```

For example, `foldl' (acc: elem: acc + elem) 0 [1 2 3]` evaluates
to `6` and `foldl' (acc: elem: { "${elem}" = elem; } // acc) {}
["a" "b"]` evaluates to `{ a = "a"; b = "b"; }`.

The first argument of `op` is the accumulator whereas the second
argument is the current element being processed.

The return value of each application of `op` is evaluated immediately,
even for intermediate values.
This way, `foldl'` can operate in constant stack space, allowing it to operate on large lists,
regardless of [max-call-depth](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-max-call-depth).

Conventionally, a fold function without the `'` ("prime") preserves laziness,
but lacks these benefits.
See also [Nixpkgs `lib.foldl`](https://nixos.org/manual/nixpkgs/unstable/#function-library-lib.lists.foldl).

Has linear time complexity in the size of the list.

## doc (lix 2.95.4)

Reduce a list by applying a binary operator, from left to right,
e.g. `foldl' op nul [x0 x1 x2 ...] = op (op (op nul x0) x1) x2)
...`. For example, `foldl' (x: y: x + y) 0 [1 2 3]` evaluates to 6.
The return value of each application of `op` is evaluated immediately,
even for intermediate values.

## doc (lix 2.96.0)

Reduce a list by applying a binary operator, from left to right,
e.g. `foldl' op nul [x0 x1 x2 ...] = op (op (op nul x0) x1) x2)
...`. For example, `foldl' (x: y: x + y) 0 [1 2 3]` evaluates to 6.
The return value of each application of `op` is evaluated immediately,
even for intermediate values.

Makes `O(n)` calls to *op*, where `n` is the size of the *list*.

## doc (nixsuper 2.35.0pre-b327961)

Reduce a list by applying a binary operator, from left to right,
e.g. `foldl' op nul [x0 x1 x2 ...] = op (op (op nul x0) x1) x2)
...`.

For example, `foldl' (acc: elem: acc + elem) 0 [1 2 3]` evaluates
to `6` and `foldl' (acc: elem: { "${elem}" = elem; } // acc) {}
["a" "b"]` evaluates to `{ a = "a"; b = "b"; }`.

The first argument of `op` is the accumulator whereas the second
argument is the current element being processed. The return value
of each application of `op` is evaluated immediately, even for
intermediate values.

# Time Complexity

O(n * T_op) where:

n = list length
T_op = `op` call evaluation time

## noogle

https://noogle.dev/f/builtins/foldl'/
