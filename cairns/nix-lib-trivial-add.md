+++
name = "nix-lib-trivial-add"
description = "lib.trivial.add -- add lib.trivial.add Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments e1, e2 Return the sum of the numbers e1 and e2."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-add", "builtins-add", "lib-add"]
related = ["nix-reference", "nix-builtin-add"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.add

source: https://noogle.dev/f/lib/trivial/add/ (fetched 2026-12-08T03:52:42Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.add`, `lib.add`

### add

## lib.trivial.add

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

e1, e2

Return the sum of the numbers e1 and e2.

##### Noogle detected

### Aliases

- builtins.add
- lib.add

Detected Type

```
add :: Number -> Number -> Number

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:4428`

```
static void prim_add(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceValue(*args[0], noPos);
    state.forceValue(*args[1], noPos);
    if (args[0]->type() == nFloat || args[1]->type() == nFloat)
        v.mkFloat(
            state.forceFloat(*args[0], noPos, "while evaluating the first argument of the addition")
            + state.forceFloat(*args[1], noPos, "while evaluating the second argument of the addition"));
    else {
        auto i1 = state.forceInt(*args[0], noPos, "while evaluating the first argument of the addition");
        auto i2 = state.forceInt(*args[1], noPos, "while evaluating the second argument of the addition");

        auto result_ = i1 + i2;
        if (auto result = result_.valueChecked(); result.has_value()) {
            v.mkInt(*result);
        } else {
            state.error<EvalError>("integer overflow in adding %1% + %2%", i1, i2).atPos(noPos).debugThrow();
        }
    }
}

```

### Implementation

The following is the current implementation of this function.

```
add

```
