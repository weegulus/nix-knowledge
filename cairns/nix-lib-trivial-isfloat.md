+++
name = "nix-lib-trivial-isfloat"
description = "lib.trivial.isFloat -- isFloat lib.trivial.isFloat Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments e Return `true` if e evaluates to a float, and `false` otherwise."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-isfloat", "builtins-isfloat", "lib-isfloat"]
related = ["nix-reference", "nix-builtin-isfloat"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.isFloat

source: https://noogle.dev/f/lib/trivial/isFloat/ (fetched 2026-12-08T03:53:16Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.isFloat`, `lib.isFloat`

### isFloat

## lib.trivial.isFloat

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

e

Return `true` if e evaluates to a float, and `false` otherwise.

##### Noogle detected

### Aliases

- builtins.isFloat
- lib.isFloat

Detected Type

```
isFloat :: a -> Bool

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:630`

```
static void prim_isFloat(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceValue(*args[0], noPos);
    v.mkBool(args[0]->type() == nFloat);
}

```

### Implementation

The following is the current implementation of this function.

```
isFloat

```
