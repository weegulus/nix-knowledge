+++
name = "nix-lib-lists-concatlists"
description = "lib.lists.concatLists -- concatLists lib.lists.concatLists Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments lists Concatenate a list of lists into a single list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-concatlists", "builtins-concatlists", "lib-concatlists"]
related = ["nix-reference", "nix-builtin-concatlists"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.concatLists

source: https://noogle.dev/f/lib/lists/concatLists/ (fetched 2026-12-08T03:37:45Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.concatLists`, `lib.concatLists`

### concatLists

## lib.lists.concatLists

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

lists

Concatenate a list of lists into a single list.

##### Noogle detected

### Aliases

- builtins.concatLists
- lib.concatLists

Detected Type

```
concatLists :: `a` -> [a]

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:3954`

```
static void prim_concatLists(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceList(*args[0], noPos, "while evaluating the first argument passed to builtins.concatLists");
    auto listView = args[0]->listView();
    state.concatLists(v, listView.span(), noPos, "while evaluating a value of the list passed to builtins.concatLists");
}

```

### Implementation

The following is the current implementation of this function.

```
concatLists

```
