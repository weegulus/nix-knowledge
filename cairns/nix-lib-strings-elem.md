+++
name = "nix-lib-strings-elem"
description = "lib.strings.elem -- elem lib.strings.elem Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments x, xs Return `true` if a value equal to x occurs in the list xs, and `false` otherwise."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-elem", "builtins-elem", "lib-elem", "lib-lists-elem"]
related = ["nix-reference", "nix-builtin-elem"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.elem

source: https://noogle.dev/f/lib/strings/elem/ (fetched 2026-12-08T03:47:06Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.elem`, `lib.elem`, `lib.lists.elem`

### elem

## lib.strings.elem

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

x, xs

Return `true` if a value equal to x occurs in the list xs, and `false` otherwise. Short-circuits and does not evaluate elements that occur in the list after the first match.

##### Noogle detected

### Aliases

- builtins.elem
- lib.elem
- lib.lists.elem

Detected Type

```
elem :: a -> [b] -> Bool

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:3929`

```
static void prim_elem(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    bool res = false;
    state.forceList(*args[1], noPos, "while evaluating the second argument passed to builtins.elem");
    for (auto elem : args[1]->listView())
        if (state.eqValues(
                *args[0], *elem, noPos, "while searching for the presence of the given element in the list")) {
            res = true;
            break;
        }
    v.mkBool(res);
}

```

### Implementation

The following is the current implementation of this function.

```
elem

```
