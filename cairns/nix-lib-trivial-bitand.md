+++
name = "nix-lib-trivial-bitand"
description = "lib.trivial.bitAnd -- bitAnd lib.trivial.bitAnd Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments e1, e2 Return the bitwise AND of the integers e1 and e2."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-bitand", "builtins-bitand", "lib-bitand"]
related = ["nix-reference", "nix-builtin-bitand"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.bitAnd

source: https://noogle.dev/f/lib/trivial/bitAnd/ (fetched 2026-12-08T03:52:45Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.bitAnd`, `lib.bitAnd`

### bitAnd

## lib.trivial.bitAnd

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

e1, e2

Return the bitwise AND of the integers e1 and e2.

##### Noogle detected

### Aliases

- builtins.bitAnd
- lib.bitAnd

Detected Type

```
bitAnd :: Int -> Int -> Int

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:4553`

```
static void prim_bitAnd(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    auto i1 = state.forceInt(*args[0], noPos, "while evaluating the first argument passed to builtins.bitAnd");
    auto i2 = state.forceInt(*args[1], noPos, "while evaluating the second argument passed to builtins.bitAnd");
    v.mkInt(i1.value & i2.value);
}

```

### Implementation

The following is the current implementation of this function.

```
bitAnd

```
