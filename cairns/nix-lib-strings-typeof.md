+++
name = "nix-lib-strings-typeof"
description = "lib.strings.typeOf -- typeOf lib.strings.typeOf Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments e Return a string representing the type of the value e, namely `\"int\"`, `\"bool\"`, `\"s..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-typeof", "builtins-typeof", "lib-typeof"]
related = ["nix-reference", "nix-builtin-typeof"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.typeOf

source: https://noogle.dev/f/lib/strings/typeOf/ (fetched 2026-12-08T03:48:49Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.typeOf`, `lib.typeOf`

### typeOf

## lib.strings.typeOf

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

e

Return a string representing the type of the value e, namely `"int"`, `"bool"`, `"string"`, `"path"`, `"null"`, `"set"`, `"list"`, `"lambda"` or `"float"`.

##### Noogle detected

### Aliases

- builtins.typeOf
- lib.typeOf

Detected Type

```
typeOf :: a -> String

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:528`

```
static void prim_typeOf(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceValue(*args[0], noPos);
    switch (args[0]->type()) {
    case nInt:
        v.mkStringNoCopy("int"_sds);
        break;
    case nBool:
        v.mkStringNoCopy("bool"_sds);
        break;
    case nString:
        v.mkStringNoCopy("string"_sds);
        break;
    case nPath:
        v.mkStringNoCopy("path"_sds);
        break;
    case nNull:
        v.mkStringNoCopy("null"_sds);
        break;
    case nAttrs:
        v.mkStringNoCopy("set"_sds);
        break;
    case nList:
        v.mkStringNoCopy("list"_sds);
        break;
    case nFunction:
        v.mkStringNoCopy("lambda"_sds);
        break;
    case nExternal:
        v.mkString(args[0]->external()->typeOf(), state.mem);
        break;
    case nFloat:
        v.mkStringNoCopy("float"_sds);
        break;
    case nThunk:
    case nFailed:
        unreachable();
    }
}

```

### Implementation

The following is the current implementation of this function.

```
typeOf

```
