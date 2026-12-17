+++
name = "nix-lib-filesystem-hashfile"
description = "lib.filesystem.hashFile -- hashFile lib.filesystem.hashFile Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments type, p Return a base-16 representation of the cryptographic hash of the file..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-filesystem-hashfile", "builtins-hashfile", "lib-hashfile"]
related = ["nix-reference", "nix-builtin-hashfile"]
status = "active"
verified = "2026-12-08"
+++

# lib.filesystem.hashFile

source: https://noogle.dev/f/lib/filesystem/hashFile/ (fetched 2026-12-08T03:33:26Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.hashFile`, `lib.hashFile`

### hashFile

## lib.filesystem.hashFile

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

type, p

Return a base-16 representation of the cryptographic hash of the file at path p. The hash algorithm specified by type must be one of `"md5"`, `"sha1"`, `"sha256"` or `"sha512"`.

##### Noogle detected

### Aliases

- builtins.hashFile
- lib.hashFile

Detected Type

```
hashFile :: String -> Path -> String

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:2402`

```
static void prim_hashFile(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    auto algo =
        state.forceStringNoCtx(*args[0], noPos, "while evaluating the first argument passed to builtins.hashFile");
    std::optional<HashAlgorithm> ha = parseHashAlgo(algo);
    if (!ha)
        state.error<EvalError>("unknown hash algorithm '%1%'", algo).atPos(noPos).debugThrow();

    auto path = state.realisePath(noPos, *args[1]);

    v.mkString(hashString(*ha, path.readFile()).to_string(HashFormat::Base16, false), state.mem);
}

```

### Implementation

The following is the current implementation of this function.

```
hashFile

```
