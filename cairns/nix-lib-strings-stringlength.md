+++
name = "nix-lib-strings-stringlength"
description = "lib.strings.stringLength -- stringLength lib.strings.stringLength Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments e Return the number of bytes of the string e."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-stringlength", "builtins-stringlength", "lib-stringlength"]
related = ["nix-reference", "nix-builtin-stringlength"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.stringLength

source: https://noogle.dev/f/lib/strings/stringLength/ (fetched 2026-12-08T03:48:29Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.stringLength`, `lib.stringLength`

### stringLength

## lib.strings.stringLength

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

e

Return the number of bytes of the string e. If e is not a string, evaluation is aborted.

##### Noogle detected

### Aliases

- builtins.stringLength
- lib.stringLength

Detected Type

```
stringLength :: String -> Int

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:4732`

```
static void prim_stringLength(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    NixStringContext context;
    auto s =
        state.coerceToString(noPos, *args[0], context, "while evaluating the argument passed to builtins.stringLength");
    v.mkInt(NixInt::Inner(s->size()));
}

```

### Implementation

The following is the current implementation of this function.

```
stringLength

```
