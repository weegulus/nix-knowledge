+++
name = "nix-lib-strings-replacestrings"
description = "lib.strings.replaceStrings -- replaceStrings lib.strings.replaceStrings Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 3 arguments from, to, s Given string s, replace every occurrence of the strings i..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-replacestrings", "builtins-replacestrings", "lib-replacestrings"]
related = ["nix-reference", "nix-builtin-replacestrings"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.replaceStrings

source: https://noogle.dev/f/lib/strings/replaceStrings/ (fetched 2026-12-08T03:48:20Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.replaceStrings`, `lib.replaceStrings`

### replaceStrings

## lib.strings.replaceStrings

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 3 arguments

from, to, s

Given string s, replace every occurrence of the strings in from with the corresponding string in to.

The argument to is lazy, that is, it is only evaluated when its corresponding pattern in from is matched in the string s

Example:

```
builtins.replaceStrings ["oo" "a"] ["a" "i"] "foobar"

```

evaluates to `"fabir"`.

Has `O(n k)` time complexity, where `n` is the length of s and `k` is the number of replacements.

##### Noogle detected

### Aliases

- builtins.replaceStrings
- lib.replaceStrings

Detected Type

```
replaceStrings :: [String] -> [String] -> String -> String

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:4919`

```
static void prim_replaceStrings(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceList(*args[0], noPos, "while evaluating the first argument passed to builtins.replaceStrings");
    state.forceList(*args[1], noPos, "while evaluating the second argument passed to builtins.replaceStrings");
    if (args[0]->listSize() != args[1]->listSize())
        state.error<EvalError>("'from' and 'to' arguments passed to builtins.replaceStrings have different lengths")
            .atPos(noPos)
            .debugThrow();

    std::vector<std::string_view> from;
    from.reserve(args[0]->listSize());
    for (auto elem : args[0]->listView())
        from.emplace_back(state.forceString(
            *elem, noPos, "while evaluating one of the strings to replace passed to builtins.replaceStrings"));

    boost::unordered_flat_map<size_t, std::string_view> cache;
    auto to = args[1]->listView();

    NixStringContext context;
    auto s = state.forceString(
        *args[2], context, noPos, "while evaluating the third argument passed to builtins.replaceStrings");

    std::string res;
    // Loops one past last character to handle the case where 'from' contains an empty string.
    for (size_t p = 0; p <= s.size();) {
        bool found = false;
        auto i = from.begin();
        auto j = to.begin();
        size_t j_index = 0;
        for (; i != from.end(); ++i, ++j, ++j_index)
            if (s.compare(p, i->size(), *i) == 0) {
                found = true;
                auto v = cache.find(j_index);
                if (v == cache.end()) {
                    NixStringContext ctx;
                    auto ts = state.forceString(
                        **j,
                        ctx,
                        noPos,
                        "while evaluating one of the replacement strings passed to builtins.replaceStrings");
                    v = (cache.emplace(j_index, ts)).first;
                    for (auto & path : ctx)
                        context.insert(path);
                }
                res += v->second;
                if (i->empty()) {
                    if (p < s.size())
                        res += s[p];
                    p++;
                } else {
                    p += i->size();
                }
                break;
            }
        if (!found) {
            if (p < s.size())
                res += s[p];
            p++;
        }
    }

    v.mkString(res, context, state.mem);
}

```

### Implementation

The following is the current implementation of this function.

```
replaceStrings

```
