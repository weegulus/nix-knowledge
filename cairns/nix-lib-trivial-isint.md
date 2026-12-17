+++
name = "nix-lib-trivial-isint"
description = "lib.trivial.isInt -- isInt lib.trivial.isInt Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments e Return `true` if e evaluates to an integer, and `false` otherwise."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-isint", "builtins-isint", "lib-isint", "lib-strings-isint"]
related = ["nix-reference", "nix-builtin-isint"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.isInt

source: https://noogle.dev/f/lib/trivial/isInt/ (fetched 2026-12-08T03:53:20Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.isInt`, `lib.isInt`, `lib.strings.isInt`

### isInt

## lib.trivial.isInt

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

e

Return `true` if e evaluates to an integer, and `false` otherwise.

##### Noogle detected

### Aliases

- builtins.isInt
- lib.isInt
- lib.strings.isInt

Detected Type

```
isInt :: a -> Bool

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:614`

```
static void prim_isInt(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceValue(*args[0], noPos);
    v.mkBool(args[0]->type() == nInt);
}

```

### Implementation

The following is the current implementation of this function.

```
isInt

```
