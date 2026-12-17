+++
name = "nix-lib-attrsets-removeattrs"
description = "lib.attrsets.removeAttrs -- removeAttrs lib.attrsets.removeAttrs Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments set, list Remove the attributes listed in list from set."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-removeattrs", "builtins-removeattrs", "lib-removeattrs"]
related = ["nix-reference", "nix-builtin-removeattrs"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.removeAttrs

source: https://noogle.dev/f/lib/attrsets/removeAttrs/ (fetched 2026-12-08T03:30:06Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.removeAttrs`, `lib.removeAttrs`

### removeAttrs

## lib.attrsets.removeAttrs

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

set, list

Remove the attributes listed in list from set. The attributes don’t have to exist in set. For instance,

```
removeAttrs { x = 1; y = 2; z = 3; } [ "a" "x" "z" ]

```

evaluates to `{ y = 2; }`.

Has `O(n + k log k)` time complexity, where `n` is number of attributes in the set and `k` is the size of list.

##### Noogle detected

### Aliases

- builtins.removeAttrs
- lib.removeAttrs

Detected Type

```
removeAttrs :: AttrSet -> [String] -> AttrSet

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:3319`

```
static void prim_removeAttrs(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceAttrs(*args[0], noPos, "while evaluating the first argument passed to builtins.removeAttrs");
    state.forceList(*args[1], noPos, "while evaluating the second argument passed to builtins.removeAttrs");

    /* Get the attribute names to be removed.
       We keep them as Attrs instead of Symbols so std::set_difference
       can be used to remove them from attrs[0]. */
    // 64: large enough to fit the attributes of a derivation
    boost::container::small_vector<Attr, 64> names;
    names.reserve(args[1]->listSize());
    for (auto elem : args[1]->listView()) {
        state.forceStringNoCtx(
            *elem, noPos, "while evaluating the values of the second argument passed to builtins.removeAttrs");
        names.emplace_back(state.symbols.create(*elem), nullptr);
    }
    std::sort(names.begin(), names.end());

    /* Copy all attributes not in that set.  Note that we don't need
       to sort v.attrs because it's a subset of an already sorted
       vector. */
    auto attrs = state.buildBindings(args[0]->attrs()->size());
    std::set_difference(
        args[0]->attrs()->begin(), args[0]->attrs()->end(), names.begin(), names.end(), std::back_inserter(attrs));
    v.mkAttrs(attrs.alreadySorted());
}

```

### Implementation

The following is the current implementation of this function.

```
removeAttrs

```
