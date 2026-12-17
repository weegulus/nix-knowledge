+++
name = "nix-lib-strings-ispath"
description = "lib.strings.isPath -- isPath lib.strings.isPath Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments e Return `true` if e evaluates to a path, and `false` otherwise."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-ispath", "builtins-ispath", "lib-filesystem-ispath", "lib-ispath"]
related = ["nix-reference", "nix-builtin-ispath"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.isPath

source: https://noogle.dev/f/lib/strings/isPath/ (fetched 2026-12-08T03:47:47Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.isPath`, `lib.filesystem.isPath`, `lib.isPath`

### isPath

## lib.strings.isPath

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

e

Return `true` if e evaluates to a path, and `false` otherwise.

##### Noogle detected

### Aliases

- builtins.isPath
- lib.isPath
- lib.filesystem.isPath

Detected Type

```
isPath :: a -> Bool

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:678`

```
static void prim_isPath(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceValue(*args[0], noPos);
    v.mkBool(args[0]->type() == nPath);
}

```

### Implementation

The following is the current implementation of this function.

```
isPath

```
