+++
name = "nix-lib-fixedpoints-fix-prime"
description = "lib.fixedPoints.fix' -- A variant of `fix` that records the original recursive attribute set in the result, in an attribute named `__unfix__`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-fixedpoints-fix-prime"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.fixedPoints.fix'

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/fixed-points.nix:118` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/fixedPoints/fix'/

A variant of `fix` that records the original recursive attribute set in the
result, in an attribute named `__unfix__`.

This is useful in combination with the `extends` function to
implement deep overriding.

# Inputs

`f`

: 1\. Function argument

# Type

```
fix' :: (a -> a) -> a
```
