+++
name = "nix-lib-trivial-mul"
description = "lib.trivial.mul -- mul lib.trivial.mul Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments e1, e2 Return the product of the numbers e1 and e2."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-mul", "builtins-mul", "lib-mul"]
related = ["nix-reference", "nix-builtin-mul"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.mul

source: https://noogle.dev/f/lib/trivial/mul/ (fetched 2026-12-08T03:53:31Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.mul`, `lib.mul`

### mul

## lib.trivial.mul

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

e1, e2

Return the product of the numbers e1 and e2.

##### Noogle detected

### Aliases

- builtins.mul
- lib.mul

Detected Type

```
mul :: Number -> Number -> Number

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:4489`

```
static void prim_mul(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceValue(*args[0], noPos);
    state.forceValue(*args[1], noPos);
    if (args[0]->type() == nFloat || args[1]->type() == nFloat)
        v.mkFloat(
            state.forceFloat(*args[0], noPos, "while evaluating the first of the multiplication")
            * state.forceFloat(*args[1], noPos, "while evaluating the second argument of the multiplication"));
    else {
        auto i1 = state.forceInt(*args[0], noPos, "while evaluating the first argument of the multiplication");
        auto i2 = state.forceInt(*args[1], noPos, "while evaluating the second argument of the multiplication");

        auto result_ = i1 * i2;

        if (auto result = result_.valueChecked(); result.has_value()) {
            v.mkInt(*result);
        } else {
            state.error<EvalError>("integer overflow in multiplying %1% * %2%", i1, i2).atPos(noPos).debugThrow();
        }
    }
}

```

### Implementation

The following is the current implementation of this function.

```
mul

```
