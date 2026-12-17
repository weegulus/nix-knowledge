+++
name = "nix-lib-debug-unsafegetattrpos"
description = "lib.debug.unsafeGetAttrPos -- unsafeGetAttrPos lib.debug.unsafeGetAttrPos Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments s, set `unsafeGetAttrPos` returns the position of the attribute nam..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-debug-unsafegetattrpos", "builtins-unsafegetattrpos", "lib-unsafegetattrpos"]
related = ["nix-reference", "nix-builtin-unsafegetattrpos"]
status = "active"
verified = "2026-12-08"
+++

# lib.debug.unsafeGetAttrPos

source: https://noogle.dev/f/lib/debug/unsafeGetAttrPos/ (fetched 2026-12-08T03:32:12Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.unsafeGetAttrPos`, `lib.unsafeGetAttrPos`

### unsafeGetAttrPos

## lib.debug.unsafeGetAttrPos

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

s, set

`unsafeGetAttrPos` returns the position of the attribute named s from set. This is used by Nixpkgs to provide location information in error messages.

##### Noogle detected

### Aliases

- builtins.unsafeGetAttrPos
- lib.unsafeGetAttrPos

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:3211`

```
static void prim_unsafeGetAttrPos(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceStringNoCtx(*args[0], noPos, "while evaluating the first argument passed to builtins.unsafeGetAttrPos");
    state.forceAttrs(*args[1], noPos, "while evaluating the second argument passed to builtins.unsafeGetAttrPos");
    auto i = args[1]->attrs()->get(state.symbols.create(*args[0]));
    if (!i)
        v.mkNull();
    else
        state.mkPos(v, i->pos);
}

```

### Implementation

The following is the current implementation of this function.

```
unsafeGetAttrPos

```
