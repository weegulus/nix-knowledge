+++
name = "nix-lib-trivial-div"
description = "lib.trivial.div -- div lib.trivial.div Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments e1, e2 Return the quotient of the numbers e1 and e2."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-div", "builtins-div", "lib-div"]
related = ["nix-reference", "nix-builtin-div"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.div

source: https://noogle.dev/f/lib/trivial/div/ (fetched 2026-12-08T03:53:02Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.div`, `lib.div`

### div

## lib.trivial.div

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

e1, e2

Return the quotient of the numbers e1 and e2.

##### Noogle detected

### Aliases

- builtins.div
- lib.div

Detected Type

```
div :: Number -> Number -> Number

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:4520`

```
static void prim_div(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceValue(*args[0], noPos);
    state.forceValue(*args[1], noPos);

    NixFloat f2 = state.forceFloat(*args[1], noPos, "while evaluating the second operand of the division");
    if (f2 == 0)
        state.error<EvalError>("division by zero").atPos(noPos).debugThrow();

    if (args[0]->type() == nFloat || args[1]->type() == nFloat) {
        v.mkFloat(state.forceFloat(*args[0], noPos, "while evaluating the first operand of the division") / f2);
    } else {
        NixInt i1 = state.forceInt(*args[0], noPos, "while evaluating the first operand of the division");
        NixInt i2 = state.forceInt(*args[1], noPos, "while evaluating the second operand of the division");
        /* Avoid division overflow as it might raise SIGFPE. */
        auto result_ = i1 / i2;
        if (auto result = result_.valueChecked(); result.has_value()) {
            v.mkInt(*result);
        } else {
            state.error<EvalError>("integer overflow in dividing %1% / %2%", i1, i2).atPos(noPos).debugThrow();
        }
    }
}

```

### Implementation

The following is the current implementation of this function.

```
div

```
