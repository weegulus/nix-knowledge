+++
name = "nix-lib-strings-isattrs"
description = "lib.strings.isAttrs -- isAttrs lib.strings.isAttrs Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments e Return `true` if e evaluates to a set, and `false` otherwise."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-isattrs", "builtins-isattrs", "lib-attrsets-isattrs", "lib-isattrs"]
related = ["nix-reference", "nix-builtin-isattrs"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.isAttrs

source: https://noogle.dev/f/lib/strings/isAttrs/ (fetched 2026-12-08T03:47:42Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.isAttrs`, `lib.attrsets.isAttrs`, `lib.isAttrs`

### isAttrs

## lib.strings.isAttrs

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

e

Return `true` if e evaluates to a set, and `false` otherwise.

##### Noogle detected

### Aliases

- builtins.isAttrs
- lib.isAttrs
- lib.attrsets.isAttrs

Detected Type

```
isAttrs :: a -> Bool

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:3304`

```
static void prim_isAttrs(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceValue(*args[0], noPos);
    v.mkBool(args[0]->type() == nAttrs);
}

```

### Implementation

The following is the current implementation of this function.

```
isAttrs

```
