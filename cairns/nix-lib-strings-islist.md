+++
name = "nix-lib-strings-islist"
description = "lib.strings.isList -- isList lib.strings.isList Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments e Return `true` if e evaluates to a list, and `false` otherwise."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-islist", "builtins-islist", "lib-islist", "lib-lists-islist"]
related = ["nix-reference", "nix-builtin-islist"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.isList

source: https://noogle.dev/f/lib/strings/isList/ (fetched 2026-12-08T03:47:46Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.isList`, `lib.isList`, `lib.lists.isList`

### isList

## lib.strings.isList

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

e

Return `true` if e evaluates to a list, and `false` otherwise.

##### Noogle detected

### Aliases

- builtins.isList
- lib.isList
- lib.lists.isList

Detected Type

```
isList :: a -> Bool

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:3746`

```
static void prim_isList(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceValue(*args[0], noPos);
    v.mkBool(args[0]->type() == nList);
}

```

### Implementation

The following is the current implementation of this function.

```
isList

```
