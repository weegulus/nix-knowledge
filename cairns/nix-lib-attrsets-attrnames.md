+++
name = "nix-lib-attrsets-attrnames"
description = "lib.attrsets.attrNames -- attrNames lib.attrsets.attrNames Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments set Return the names of the attributes in the set set in an alphabetically sor..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-attrnames", "builtins-attrnames", "lib-attrnames"]
related = ["nix-reference", "nix-builtin-attrnames"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.attrNames

source: https://noogle.dev/f/lib/attrsets/attrNames/ (fetched 2026-12-08T03:28:59Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.attrNames`, `lib.attrNames`

### attrNames

## lib.attrsets.attrNames

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

set

Return the names of the attributes in the set set in an alphabetically sorted list. For instance, `builtins.attrNames { y = 1; x = "foo"; }` evaluates to `[ "x" "y" ]`.

Has `O(n log n)` time complexity, where `n` is number of attributes in the set.

##### Noogle detected

### Aliases

- builtins.attrNames
- lib.attrNames

Detected Type

```
attrNames :: AttrSet -> [String]

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:3121`

```
static void prim_attrNames(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceAttrs(*args[0], noPos, "while evaluating the argument passed to builtins.attrNames");

    auto list = state.buildList(args[0]->attrs()->size());

    for (const auto & [n, i] : enumerate(*args[0]->attrs()))
        list[n] = Value::toPtr(state.symbols[i.name]);

    std::sort(list.begin(), list.end(), [](Value * v1, Value * v2) { return v1->string_view() < v2->string_view(); });

    v.mkList(list);
}

```

### Implementation

The following is the current implementation of this function.

```
attrNames

```
