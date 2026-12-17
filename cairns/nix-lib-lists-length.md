+++
name = "nix-lib-lists-length"
description = "lib.lists.length -- length lib.lists.length Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments e Return the length of the list e."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-length", "builtins-length", "lib-length"]
related = ["nix-reference", "nix-builtin-length"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.length

source: https://noogle.dev/f/lib/lists/length/ (fetched 2026-12-08T03:38:23Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.length`, `lib.length`

### length

## lib.lists.length

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

e

Return the length of the list e.

##### Noogle detected

### Aliases

- builtins.length
- lib.length

Detected Type

```
length :: [a] -> Int

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:3971`

```
static void prim_length(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceList(*args[0], noPos, "while evaluating the first argument passed to builtins.length");
    v.mkInt(args[0]->listSize());
}

```

### Implementation

The following is the current implementation of this function.

```
length

```
