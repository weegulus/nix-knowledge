+++
name = "nix-lib-trivial-sub"
description = "lib.trivial.sub -- sub lib.trivial.sub Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments e1, e2 Return the difference between the numbers e1 and e2."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-sub", "builtins-sub", "lib-sub"]
related = ["nix-reference", "nix-builtin-sub"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.sub

source: https://noogle.dev/f/lib/trivial/sub/ (fetched 2026-12-08T03:53:45Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.sub`, `lib.sub`

### sub

## lib.trivial.sub

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

e1, e2

Return the difference between the numbers e1 and e2.

##### Noogle detected

### Aliases

- builtins.sub
- lib.sub

Detected Type

```
sub :: Number -> Number -> Number

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:4458`

```
static void prim_sub(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceValue(*args[0], noPos);
    state.forceValue(*args[1], noPos);
    if (args[0]->type() == nFloat || args[1]->type() == nFloat)
        v.mkFloat(
            state.forceFloat(*args[0], noPos, "while evaluating the first argument of the subtraction")
            - state.forceFloat(*args[1], noPos, "while evaluating the second argument of the subtraction"));
    else {
        auto i1 = state.forceInt(*args[0], noPos, "while evaluating the first argument of the subtraction");
        auto i2 = state.forceInt(*args[1], noPos, "while evaluating the second argument of the subtraction");

        auto result_ = i1 - i2;

        if (auto result = result_.valueChecked(); result.has_value()) {
            v.mkInt(*result);
        } else {
            state.error<EvalError>("integer overflow in subtracting %1% - %2%", i1, i2).atPos(noPos).debugThrow();
        }
    }
}

```

### Implementation

The following is the current implementation of this function.

```
sub

```
