+++
name = "nix-lib-trivial-deepseq"
description = "lib.trivial.deepSeq -- deepSeq lib.trivial.deepSeq Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments e1, e2 This is like `seq e1 e2`, except that e1 is evaluated deeply: if it’s a list..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-deepseq", "builtins-deepseq", "lib-deepseq"]
related = ["nix-reference", "nix-builtin-deepseq"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.deepSeq

source: https://noogle.dev/f/lib/trivial/deepSeq/ (fetched 2026-12-08T03:52:59Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.deepSeq`, `lib.deepSeq`

### deepSeq

## lib.trivial.deepSeq

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

e1, e2

This is like `seq e1 e2`, except that e1 is evaluated deeply: if it’s a list or set, its elements or attributes are also evaluated recursively.

##### Noogle detected

### Aliases

- builtins.deepSeq
- lib.deepSeq

Detected Type

```
deepSeq :: a -> b -> b

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:1304`

```
static void prim_deepSeq(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceValueDeep(*args[0]);
    state.forceValue(*args[1], noPos);
    v = *args[1];
}

```

### Implementation

The following is the current implementation of this function.

```
deepSeq

```
