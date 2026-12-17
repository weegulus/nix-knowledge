+++
name = "nix-lib-trivial-bitor"
description = "lib.trivial.bitOr -- bitOr lib.trivial.bitOr Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments e1, e2 Return the bitwise OR of the integers e1 and e2."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-bitor", "builtins-bitor", "lib-bitor"]
related = ["nix-reference", "nix-builtin-bitor"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.bitOr

source: https://noogle.dev/f/lib/trivial/bitOr/ (fetched 2026-12-08T03:52:47Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.bitOr`, `lib.bitOr`

### bitOr

## lib.trivial.bitOr

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

e1, e2

Return the bitwise OR of the integers e1 and e2.

##### Noogle detected

### Aliases

- builtins.bitOr
- lib.bitOr

Detected Type

```
bitOr :: Int -> Int -> Int

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:4569`

```
static void prim_bitOr(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    auto i1 = state.forceInt(*args[0], noPos, "while evaluating the first argument passed to builtins.bitOr");
    auto i2 = state.forceInt(*args[1], noPos, "while evaluating the second argument passed to builtins.bitOr");

    v.mkInt(i1.value | i2.value);
}

```

### Implementation

The following is the current implementation of this function.

```
bitOr

```
