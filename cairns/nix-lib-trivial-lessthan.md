+++
name = "nix-lib-trivial-lessthan"
description = "lib.trivial.lessThan -- lessThan lib.trivial.lessThan Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments e1, e2 Return `true` if the value e1 is less than the value e2, and `false` other..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-lessthan", "builtins-lessthan", "lib-lessthan"]
related = ["nix-reference", "nix-builtin-lessthan"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.lessThan

source: https://noogle.dev/f/lib/trivial/lessThan/ (fetched 2026-12-08T03:53:21Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.lessThan`, `lib.lessThan`

### lessThan

## lib.trivial.lessThan

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

e1, e2

Return `true` if the value e1 is less than the value e2, and `false` otherwise. Evaluation aborts if either e1 or e2 does not evaluate to a number, string or path. Furthermore, it aborts if e2 does not match e1's type according to the aforementioned classification of number, string or path.

##### Noogle detected

### Aliases

- builtins.lessThan
- lib.lessThan

Detected Type

```
lessThan :: Number -> Number -> Bool

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:4603`

```
static void prim_lessThan(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceValue(*args[0], noPos);
    state.forceValue(*args[1], noPos);
    // pos is exact here, no need for a message.
    CompareValues comp(state, noPos, "");
    v.mkBool(comp(args[0], args[1]));
}

```

### Implementation

The following is the current implementation of this function.

```
lessThan

```
