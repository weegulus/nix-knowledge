+++
name = "nix-lib-hashstring"
description = "lib.hashString -- hashString lib.hashString Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments type, s Return a base-16 representation of the cryptographic hash of string s."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-hashstring", "builtins-hashstring"]
related = ["nix-reference", "nix-builtin-hashstring"]
status = "active"
verified = "2026-12-08"
+++

# lib.hashString

source: https://noogle.dev/f/lib/hashString/ (fetched 2026-12-08T03:36:18Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.hashString`

### hashString

## lib.hashString

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

type, s

Return a base-16 representation of the cryptographic hash of string s. The hash algorithm specified by type must be one of `"md5"`, `"sha1"`, `"sha256"` or `"sha512"`.

##### Noogle detected

### Aliases

- builtins.hashString

Detected Type

```
hashString :: String -> String -> String

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:4751`

```
static void prim_hashString(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    auto algo =
        state.forceStringNoCtx(*args[0], noPos, "while evaluating the first argument passed to builtins.hashString");
    std::optional<HashAlgorithm> ha = parseHashAlgo(algo);
    if (!ha)
        state.error<EvalError>("unknown hash algorithm '%1%'", algo).atPos(noPos).debugThrow();

    NixStringContext context; // discarded
    auto s = state.forceString(
        *args[1], context, noPos, "while evaluating the second argument passed to builtins.hashString");

    v.mkString(hashString(*ha, s).to_string(HashFormat::Base16, false), state.mem);
}

```

### Implementation

The following is the current implementation of this function.

```
hashString

```
