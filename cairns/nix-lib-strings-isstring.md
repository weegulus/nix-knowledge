+++
name = "nix-lib-strings-isstring"
description = "lib.strings.isString -- isString lib.strings.isString Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments e Return `true` if e evaluates to a string, and `false` otherwise."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-isstring", "builtins-isstring", "lib-isstring"]
related = ["nix-reference", "nix-builtin-isstring"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.isString

source: https://noogle.dev/f/lib/strings/isString/ (fetched 2026-12-08T03:47:50Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.isString`, `lib.isString`

### isString

## lib.strings.isString

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

e

Return `true` if e evaluates to a string, and `false` otherwise.

##### Noogle detected

### Aliases

- builtins.isString
- lib.isString

Detected Type

```
isString :: a -> Bool

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:646`

```
static void prim_isString(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceValue(*args[0], noPos);
    v.mkBool(args[0]->type() == nString);
}

```

### Implementation

The following is the current implementation of this function.

```
isString

```
