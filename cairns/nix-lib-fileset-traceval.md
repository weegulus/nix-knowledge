+++
name = "nix-lib-fileset-traceval"
description = "lib.fileset.traceVal -- Incrementally evaluate and trace a file set in a pretty way."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-fileset-traceval"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.fileset.traceVal

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/fileset/default.nix:303` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/fileset/traceVal/

Incrementally evaluate and trace a file set in a pretty way.
This function is only intended for debugging purposes.
The exact tracing format is unspecified and may change.

This function returns the given file set.
In comparison, [`trace`](#function-library-lib.fileset.trace) takes another argument to return.

This variant is useful for tracing file sets passed as arguments to other functions.

# Inputs

`fileset`

: The file set to trace and return.

  This argument can also be a path,
  which gets [implicitly coerced to a file set](#sec-fileset-path-coercion).

# Type

```
traceVal :: FileSet -> FileSet
```

# Examples
:::{.example}
## `lib.fileset.traceVal` usage example

```nix
toSource {
  root = ./.;
  fileset = traceVal (unions [
    ./Makefile
    ./src
    ./tests/run.sh
  ]);
}
=>
trace: /home/user/src/myProject
trace: - Makefile (regular)
trace: - src (all files in directory)
trace: - tests
trace:   - run.sh (regular)
"/nix/store/...-source"
```

:::
