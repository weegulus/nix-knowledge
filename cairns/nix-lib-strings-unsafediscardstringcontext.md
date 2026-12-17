+++
name = "nix-lib-strings-unsafediscardstringcontext"
description = "lib.strings.unsafeDiscardStringContext -- unsafeDiscardStringContext lib.strings.unsafeDiscardStringContext Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments s Discard the string context from a value tha..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-unsafediscardstringcontext", "builtins-unsafediscardstringcontext", "lib-unsafediscardstringcontext"]
related = ["nix-reference", "nix-builtin-unsafediscardstringcontext"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.unsafeDiscardStringContext

source: https://noogle.dev/f/lib/strings/unsafeDiscardStringContext/ (fetched 2026-12-08T03:48:50Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.unsafeDiscardStringContext`, `lib.unsafeDiscardStringContext`

### unsafeDiscardStringContext

## lib.strings.unsafeDiscardStringContext

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

s

Discard the string context from a value that can be coerced to a string.

##### Noogle detected

### Aliases

- builtins.unsafeDiscardStringContext
- lib.unsafeDiscardStringContext

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops/context.cc:10`

```
static void prim_unsafeDiscardStringContext(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    NixStringContext context;
    auto s = state.coerceToString(
        noPos, *args[0], context, "while evaluating the argument passed to builtins.unsafeDiscardStringContext");
    v.mkString(*s, state.mem);
}

```

### Implementation

The following is the current implementation of this function.

```
unsafeDiscardStringContext

```
