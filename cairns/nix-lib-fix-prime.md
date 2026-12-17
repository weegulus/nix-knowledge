+++
name = "nix-lib-fix-prime"
description = "lib.fix' -- A variant of `fix` that records the original recursive attribute set in the result, in an attribute named `__unfix__`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-fix-prime"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.fix'

source: https://noogle.dev/f/lib/fix'/ (fetched 2026-12-08T03:33:54Z, noogle's nixpkgs master, not the pin this reference was generated from)

### fix'

## lib.fix'

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

A variant of `fix` that records the original recursive attribute set in the result, in an attribute named `__unfix__`.

This is useful in combination with the `extends` function to implement deep overriding.

### Inputs

`f`

1. Function argument

### Type

```
fix' :: (a -> a) -> a

```

(lib.fixedPoints.fix')

##### Noogle detected

### Aliases

- lib.fixedPoints.fix'

### Implementation

The following is the current implementation of this function.

```
fix' =
    f:
    let
      x = f x // {
        __unfix__ = f;
      };
    in
    x;

```
