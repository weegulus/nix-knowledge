+++
name = "nix-lib-strings-fromjson"
description = "lib.strings.fromJSON -- fromJSON lib.strings.fromJSON Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments e Convert a JSON string to a Nix value."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-fromjson", "builtins-fromjson", "lib-fromjson"]
related = ["nix-reference", "nix-builtin-fromjson"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.fromJSON

source: https://noogle.dev/f/lib/strings/fromJSON/ (fetched 2026-12-08T03:47:29Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.fromJSON`, `lib.fromJSON`

### fromJSON

## lib.strings.fromJSON

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

e

Convert a JSON string to a Nix value. For example,

```
builtins.fromJSON ''{"x": [1, 2, 3], "y": null}''

```

returns the value `{ x = [ 1 2 3 ]; y = null; }`.

##### Noogle detected

### Aliases

- builtins.fromJSON
- lib.fromJSON

Detected Type

```
fromJSON :: String -> a

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:2721`

```
static void prim_fromJSON(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    auto s = state.forceStringNoCtx(*args[0], noPos, "while evaluating the first argument passed to builtins.fromJSON");
    try {
        parseJSON(state, s, v);
    } catch (JSONParseError & e) {
        e.addTrace(nullptr, "while decoding a JSON string");
        throw;
    }
}

```

### Implementation

The following is the current implementation of this function.

```
fromJSON

```
