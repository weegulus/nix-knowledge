+++
name = "nix-lib-attrsets-foldlattrs"
description = "lib.attrsets.foldlAttrs -- Like `lib.lists.foldl'` but for attribute sets."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-foldlattrs", "lib-foldlattrs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.foldlAttrs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:782` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.foldlAttrs`

noogle: https://noogle.dev/f/lib/attrsets/foldlAttrs/

Like [`lib.lists.foldl'`](#function-library-lib.lists.foldl-prime) but for attribute sets.
Iterates over every name-value pair in the given attribute set.
The result of the callback function is often called `acc` for accumulator. It is passed between callbacks from left to right and the final `acc` is the return value of `foldlAttrs`.

::: {.note}
There is a completely different function `lib.foldAttrs`
which has nothing to do with this function, despite the similar name.
:::

# Inputs

`f`

: 1\. Function argument

`init`

: 2\. Function argument

`set`

: 3\. Function argument

# Type

```
foldlAttrs :: ( a -> String -> b -> a ) -> a -> { [String] :: b } -> a
```

# Examples
:::{.example}
## `lib.attrsets.foldlAttrs` usage example

```nix
foldlAttrs
  (acc: name: value: {
    sum = acc.sum + value;
    names = acc.names ++ [name];
  })
  { sum = 0; names = []; }
  {
    foo = 1;
    bar = 10;
  }
->
  {
    sum = 11;
    names = ["bar" "foo"];
  }

foldlAttrs
  (throw "function not needed")
  123
  {};
->
  123

foldlAttrs
  (acc: _: _: acc)
  3
  { z = throw "value not needed"; a = throw "value not needed"; };
->
  3

The accumulator doesn't have to be an attrset.
It can be as simple as a number or string.

foldlAttrs
  (acc: _: v: acc * 10 + v)
  1
  { z = 1; a = 2; };
->
  121
```

:::
