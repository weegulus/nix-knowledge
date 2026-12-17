---
source: cairns/nixpkgs-man-using-overrides-lib-makeoverridable.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-using-overrides-lib-makeoverridable

> nixpkgs manual, using/overrides.chapter.md: lib.makeOverridable -- The function `lib.makeOverridable` is used to make the result of a function easily customizable.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/using/overrides.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-lib-makeOverridable

## lib.makeOverridable {#sec-lib-makeOverridable}

The function `lib.makeOverridable` is used to make the result of a function easily customizable. This utility only makes sense for functions that accept an argument set and return an attribute set.

Example usage:

```nix
{
  f =
    { a, b }:
    {
      result = a + b;
    };
  c = lib.makeOverridable f {
    a = 1;
    b = 2;
  };
}
```

The variable `c` is the value of the `f` function applied with some default arguments. Hence the value of `c.result` is `3`, in this example.

The variable `c` however also has some additional functions, like
[c.override](#sec-pkg-override) which can be used to override the
default arguments. In this example the value of
`(c.override { a = 4; }).result` is 6.

## Related cairns

- [[nix-reference]]
