+++
name = "nix-lib-lists-map"
description = "lib.lists.map -- map lib.lists.map Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments f, list Apply the function f to each element in the list list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-map", "builtins-map", "lib-map"]
related = ["nix-reference", "nix-builtin-map"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.map

source: https://noogle.dev/f/lib/lists/map/ (fetched 2026-12-08T03:38:26Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.map`, `lib.map`

### map

## lib.lists.map

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

f, list

Apply the function f to each element in the list list. For example,

```
map (x: "foo" + x) [ "bar" "bla" "abc" ]

```

evaluates to `[ "foobar" "foobla" "fooabc" ]`.

Has `O(n)` time complexity, where `n` is the size of the list. Note that no calls to f are performed by the builtin, but f itself is evaluated and its type is checked eagerly. The function f is called on demand when a resulting list element is evaluated.

##### Noogle detected

### Aliases

- builtins.map
- lib.map

Detected Type

```
map :: (a -> b) -> [a] -> [b]

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:3841`

```
static void prim_map(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceList(*args[1], noPos, "while evaluating the second argument passed to builtins.map");

    if (args[1]->listSize() == 0) {
        v = *args[1];
        return;
    }

    state.forceFunction(*args[0], noPos, "while evaluating the first argument passed to builtins.map");

    auto list = state.buildList(args[1]->listSize());
    for (const auto & [n, v] : enumerate(list))
        (v = state.allocValue())->mkApp(args[0], args[1]->listView()[n]);
    v.mkList(list);
}

```

### Implementation

The following is the current implementation of this function.

```
map

```
