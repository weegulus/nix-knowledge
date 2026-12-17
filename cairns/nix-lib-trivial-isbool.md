+++
name = "nix-lib-trivial-isbool"
description = "lib.trivial.isBool -- isBool lib.trivial.isBool Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments e Return `true` if e evaluates to a bool, and `false` otherwise."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-isbool", "builtins-isbool", "lib-isbool"]
related = ["nix-reference", "nix-builtin-isbool"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.isBool

source: https://noogle.dev/f/lib/trivial/isBool/ (fetched 2026-12-08T03:53:15Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.isBool`, `lib.isBool`

### isBool

## lib.trivial.isBool

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

e

Return `true` if e evaluates to a bool, and `false` otherwise.

##### Noogle detected

### Aliases

- builtins.isBool
- lib.isBool

Detected Type

```
isBool :: a -> Bool

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:662`

```
static void prim_isBool(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceValue(*args[0], noPos);
    v.mkBool(args[0]->type() == nBool);
}

```

### Implementation

The following is the current implementation of this function.

```
isBool

```
