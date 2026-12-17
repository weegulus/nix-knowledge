+++
name = "nix-lib-sources-filtersource"
description = "lib.sources.filterSource -- filterSource lib.sources.filterSource Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments e1, e2 Warning `filterSource` should not be used to filter store paths."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-sources-filtersource", "builtins-filtersource", "lib-filtersource"]
related = ["nix-reference", "nix-builtin-filtersource"]
status = "active"
verified = "2026-12-08"
+++

# lib.sources.filterSource

source: https://noogle.dev/f/lib/sources/filterSource/ (fetched 2026-12-08T03:46:16Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.filterSource`, `lib.filterSource`

### filterSource

## lib.sources.filterSource

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

e1, e2

Warning

`filterSource` should not be used to filter store paths. Since `filterSource` uses the name of the input directory while naming the output directory, doing so produces a directory name in the form of `<hash2>-<hash>-<name>`, where `<hash>-<name>` is the name of the input directory. Since `<hash>` depends on the unfiltered directory, the name of the output directory indirectly depends on files that are filtered out by the function. This triggers a rebuild even when a filtered out file is changed. Use `builtins.path` instead, which allows specifying the name of the output directory.

This function allows you to copy sources into the Nix store while filtering certain files. For instance, suppose that you want to use the directory `source-dir` as an input to a Nix expression, e.g.

```
stdenv.mkDerivation {
  ...
  src = ./source-dir;
}

```

However, if `source-dir` is a Subversion working copy, then all of those annoying `.svn` subdirectories are also copied to the store. Worse, the contents of those directories may change a lot, causing lots of spurious rebuilds. With `filterSource` you can filter out the `.svn` directories:

```
src = builtins.filterSource
  (path: type: type != "directory" || baseNameOf path != ".svn")
  ./source-dir;

```

Thus, the first argument e1 must be a predicate function that is called for each regular file, directory or symlink in the source tree e2. If the function returns `true`, the file is copied to the Nix store, otherwise it is omitted. The function is called with two arguments. The first is the full path of the file. The second is a string that identifies the type of the file, which is either `"regular"`, `"directory"`, `"symlink"` or `"unknown"` (for other kinds of files such as device nodes or fifos — but note that those cannot be copied to the Nix store, so if the predicate returns `true` for them, the copy fails). If you exclude a directory, the entire corresponding subtree of e2 is excluded.

##### Noogle detected

### Aliases

- builtins.filterSource
- lib.filterSource

Detected Type

```
filterSource :: (Path -> String -> Bool) -> Path -> StorePath

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:2962`

```
static void prim_filterSource(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    NixStringContext context;
    auto path = state.coerceToPath(
        noPos,
        *args[1],
        context,
        "while evaluating the second argument (the path to filter) passed to 'builtins.filterSource'");
    state.forceFunction(*args[0], noPos, "while evaluating the first argument passed to builtins.filterSource");

    addPath(state, path.baseName(), path, args[0], ContentAddressMethod::Raw::NixArchive, std::nullopt, v, context);
}

```

### Implementation

The following is the current implementation of this function.

```
filterSource

```
