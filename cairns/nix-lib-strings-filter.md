+++
name = "nix-lib-strings-filter"
description = "lib.strings.filter -- filter lib.strings.filter Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments f, list Return a list consisting of the elements of list for which the function f ret..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-filter", "builtins-filter", "lib-filter", "lib-lists-filter"]
related = ["nix-reference", "nix-builtin-filter"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.filter

source: https://noogle.dev/f/lib/strings/filter/ (fetched 2026-12-08T03:47:24Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.filter`, `lib.filter`, `lib.lists.filter`

### filter

## lib.strings.filter

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

f, list

Return a list consisting of the elements of list for which the function f returns `true`. Has linear time complexity in the size of the input list.

##### Noogle detected

### Aliases

- builtins.filter
- lib.filter
- lib.lists.filter

Detected Type

```
filter :: (a -> Bool) -> [a] -> [a]

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:3881`

```
static void prim_filter(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceList(*args[1], noPos, "while evaluating the second argument passed to builtins.filter");

    if (args[1]->listSize() == 0) {
        v = *args[1];
        return;
    }

    state.forceFunction(*args[0], noPos, "while evaluating the first argument passed to builtins.filter");

    auto len = args[1]->listSize();
    SmallValueVector<nonRecursiveStackReservation> vs(len);
    size_t k = 0;

    bool same = true;
    for (size_t n = 0; n < len; ++n) {
        Value res;
        state.callFunction(*args[0], *args[1]->listView()[n], res, noPos);
        if (state.forceBool(
                res, noPos, "while evaluating the return value of the filtering function passed to builtins.filter"))
            vs[k++] = args[1]->listView()[n];
        else
            same = false;
    }

    if (same)
        v = *args[1];
    else {
        auto list = state.buildList(k);
        for (const auto & [n, v] : enumerate(list))
            v = vs[n];
        v.mkList(list);
    }
}

```

### Implementation

The following is the current implementation of this function.

```
filter

```
