+++
name = "nix-lib-trivial-seq"
description = "lib.trivial.seq -- seq lib.trivial.seq Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments e1, e2 Evaluate e1, then evaluate and return e2."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-seq", "builtins-seq", "lib-seq"]
related = ["nix-reference", "nix-builtin-seq"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.seq

source: https://noogle.dev/f/lib/trivial/seq/ (fetched 2026-12-08T03:53:40Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.seq`, `lib.seq`

### seq

## lib.trivial.seq

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

e1, e2

Evaluate e1, then evaluate and return e2. This ensures that a computation is strict in the value of e1.

##### Noogle detected

### Aliases

- builtins.seq
- lib.seq

Detected Type

```
seq :: a -> b -> b

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:1285`

```
static void prim_seq(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceValue(*args[0], noPos);
    state.forceValue(*args[1], noPos);
    v = *args[1];
}

```

### Implementation

The following is the current implementation of this function.

```
seq

```
