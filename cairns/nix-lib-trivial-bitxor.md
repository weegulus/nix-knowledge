+++
name = "nix-lib-trivial-bitxor"
description = "lib.trivial.bitXor -- bitXor lib.trivial.bitXor Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments e1, e2 Return the bitwise XOR of the integers e1 and e2."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-bitxor", "builtins-bitxor", "lib-bitxor"]
related = ["nix-reference", "nix-builtin-bitxor"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.bitXor

source: https://noogle.dev/f/lib/trivial/bitXor/ (fetched 2026-12-08T03:52:49Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.bitXor`, `lib.bitXor`

### bitXor

## lib.trivial.bitXor

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

e1, e2

Return the bitwise XOR of the integers e1 and e2.

##### Noogle detected

### Aliases

- builtins.bitXor
- lib.bitXor

Detected Type

```
bitXor :: Int -> Int -> Int

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:4586`

```
static void prim_bitXor(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    auto i1 = state.forceInt(*args[0], noPos, "while evaluating the first argument passed to builtins.bitXor");
    auto i2 = state.forceInt(*args[1], noPos, "while evaluating the second argument passed to builtins.bitXor");

    v.mkInt(i1.value ^ i2.value);
}

```

### Implementation

The following is the current implementation of this function.

```
bitXor

```
