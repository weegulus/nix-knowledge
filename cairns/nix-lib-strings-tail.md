+++
name = "nix-lib-strings-tail"
description = "lib.strings.tail -- tail lib.strings.tail Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments list Return the list without its first item; abort evaluation if the argument isn’t a lis..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-tail", "builtins-tail", "lib-lists-tail", "lib-tail"]
related = ["nix-reference", "nix-builtin-tail"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.tail

source: https://noogle.dev/f/lib/strings/tail/ (fetched 2026-12-08T03:48:33Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.tail`, `lib.lists.tail`, `lib.tail`

### tail

## lib.strings.tail

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

list

Return the list without its first item; abort evaluation if the argument isn’t a list or is an empty list.

Warning

This function should generally be avoided since it's inefficient: unlike Haskell's `tail`, it takes O(n) time, so recursing over a list by repeatedly calling `tail` takes O(n^2) time.

##### Noogle detected

### Aliases

- builtins.tail
- lib.tail
- lib.lists.tail

Detected Type

```
tail :: [a] -> [a]

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:3812`

```
static void prim_tail(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceList(*args[0], noPos, "while evaluating the first argument passed to 'builtins.tail'");
    if (args[0]->listSize() == 0)
        state.error<EvalError>("'builtins.tail' called on an empty list").atPos(noPos).debugThrow();

    auto list = state.buildList(args[0]->listSize() - 1);
    for (const auto & [n, v] : enumerate(list))
        v = args[0]->listView()[n + 1];
    v.mkList(list);
}

```

### Implementation

The following is the current implementation of this function.

```
tail

```
