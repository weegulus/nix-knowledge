+++
name = "nix-lib-trivial-readfile"
description = "lib.trivial.readFile -- readFile lib.trivial.readFile Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments path Return the contents of the file path as a string."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-readfile", "builtins-readfile", "lib-readfile", "lib-strings-readfile"]
related = ["nix-reference", "nix-builtin-readfile"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.readFile

source: https://noogle.dev/f/lib/trivial/readFile/ (fetched 2026-12-08T03:53:37Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.readFile`, `lib.readFile`, `lib.strings.readFile`

### readFile

## lib.trivial.readFile

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

path

Return the contents of the file path as a string.

##### Noogle detected

### Aliases

- builtins.readFile
- lib.readFile
- lib.strings.readFile

Detected Type

```
readFile :: Path -> String

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:2173`

```
static void prim_readFile(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    auto path = state.realisePath(noPos, *args[0]);
    auto s = path.readFile();
    if (s.find((char) 0) != std::string::npos)
        state.error<EvalError>("the contents of the file '%1%' cannot be represented as a Nix string", path)
            .atPos(noPos)
            .debugThrow();
    StorePathSet refs;
    if (state.store->isInStore(path.path.abs())) {
        try {
            refs = state.store->queryPathInfo(state.store->toStorePath(path.path.abs()).first)->references;
        } catch (Error &) { // FIXME: should be InvalidPathError
        }
        // Re-scan references to filter down to just the ones that actually occur in the file.
        auto refsSink = PathRefScanSink::fromPaths(refs);
        refsSink << s;
        refs = refsSink.getResultPaths();
    }
    NixStringContext context;
    for (auto && p : std::move(refs)) {
        context.insert(
            NixStringContextElem::Opaque{
                .path = std::move((StorePath &&) p),
            });
    }
    v.mkString(s, context, state.mem);
}

```

### Implementation

The following is the current implementation of this function.

```
readFile

```
