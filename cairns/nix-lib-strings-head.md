+++
name = "nix-lib-strings-head"
description = "lib.strings.head -- head lib.strings.head Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments list Return the first element of a list; abort evaluation if the argument isn’t a list or..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-head", "builtins-head", "lib-head", "lib-lists-head"]
related = ["nix-reference", "nix-builtin-head"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.head

source: https://noogle.dev/f/lib/strings/head/ (fetched 2026-12-08T03:47:39Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.head`, `lib.head`, `lib.lists.head`

### head

## lib.strings.head

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

list

Return the first element of a list; abort evaluation if the argument isn’t a list or is an empty list. You can test whether a list is empty by comparing it with `[]`.

Has constant time complexity.

##### Noogle detected

### Aliases

- builtins.head
- lib.head
- lib.lists.head

Detected Type

```
head :: [a] -> a

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:3787`

```
static void prim_head(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceList(*args[0], noPos, "while evaluating the first argument passed to 'builtins.head'");
    if (args[0]->listSize() == 0)
        state.error<EvalError>("'builtins.head' called on an empty list").atPos(noPos).debugThrow();
    state.forceValue(*args[0]->listView()[0], noPos);
    v = *args[0]->listView()[0];
}

```

### Implementation

The following is the current implementation of this function.

```
head

```
