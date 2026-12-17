+++
name = "nix-lib-strings-genlist"
description = "lib.strings.genList -- genList lib.strings.genList Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments generator, length Generate list of size length, with each element i equal to the va..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-genlist", "builtins-genlist", "lib-genlist", "lib-lists-genlist"]
related = ["nix-reference", "nix-builtin-genlist"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.genList

source: https://noogle.dev/f/lib/strings/genList/ (fetched 2026-12-08T03:47:31Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.genList`, `lib.genList`, `lib.lists.genList`

### genList

## lib.strings.genList

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

generator, length

Generate list of size length, with each element i equal to the value returned by generator `i`. For example,

```
builtins.genList (x: x * x) 5

```

returns the list `[ 0 1 4 9 16 ]`.

Has linear time complexity.

##### Noogle detected

### Aliases

- builtins.genList
- lib.genList
- lib.lists.genList

Detected Type

```
genList :: (Int -> a) -> Int -> [a]

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:4111`

```
static void prim_genList(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    auto len_ =
        state.forceInt(*args[1], noPos, "while evaluating the second argument passed to builtins.genList").value;

    if (len_ < 0 || std::make_unsigned_t<NixInt::Inner>(len_) > std::numeric_limits<size_t>::max())
        state.error<EvalError>("cannot create list of size %1%", len_).atPos(noPos).debugThrow();

    size_t len = size_t(len_);

    // More strict than strictly (!) necessary, but acceptable
    // as evaluating map without accessing any values makes little sense.
    state.forceFunction(*args[0], noPos, "while evaluating the first argument passed to builtins.genList");

    auto list = state.buildList(len);
    for (const auto & [n, v] : enumerate(list)) {
        auto arg = state.allocValue();
        arg->mkInt(n);
        (v = state.allocValue())->mkApp(args[0], arg);
    }
    v.mkList(list);
}

```

### Implementation

The following is the current implementation of this function.

```
genList

```
