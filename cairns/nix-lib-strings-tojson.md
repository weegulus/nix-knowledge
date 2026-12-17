+++
name = "nix-lib-strings-tojson"
description = "lib.strings.toJSON -- toJSON lib.strings.toJSON Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments e Return a string containing a JSON representation of e."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-tojson", "builtins-tojson", "lib-tojson"]
related = ["nix-reference", "nix-builtin-tojson"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.toJSON

source: https://noogle.dev/f/lib/strings/toJSON/ (fetched 2026-12-08T03:48:38Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.toJSON`, `lib.toJSON`

### toJSON

## lib.strings.toJSON

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

e

Return a string containing a JSON representation of e. Strings, integers, floats, booleans, nulls and lists are mapped to their JSON equivalents. Sets (except derivations) are represented as objects. Derivations are translated to a JSON string containing the derivation’s output path. Paths are copied to the store and represented as a JSON string of the resulting store path.

##### Noogle detected

### Aliases

- builtins.toJSON
- lib.toJSON

Detected Type

```
toJSON :: a -> String

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:2698`

```
static void prim_toJSON(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    std::ostringstream out;
    NixStringContext context;
    printValueAsJSON(state, true, *args[0], noPos, out, context);
    v.mkString(out.view(), context, state.mem);
}

```

### Implementation

The following is the current implementation of this function.

```
toJSON

```
