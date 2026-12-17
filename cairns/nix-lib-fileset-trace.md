+++
name = "nix-lib-fileset-trace"
description = "lib.fileset.trace -- Incrementally evaluate and trace a file set in a pretty way."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-fileset-trace"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.fileset.trace

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/fileset/default.nix:245` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/fileset/trace/

Incrementally evaluate and trace a file set in a pretty way.
This function is only intended for debugging purposes.
The exact tracing format is unspecified and may change.

This function takes a final argument to return.
In comparison, [`traceVal`](#function-library-lib.fileset.traceVal) returns
the given file set argument.

This variant is useful for tracing file sets in the Nix repl.

# Inputs

`fileset`

: The file set to trace.

  This argument can also be a path,
  which gets [implicitly coerced to a file set](#sec-fileset-path-coercion).

`val`

: The value to return.

# Type

```
trace :: FileSet -> Any -> Any
```

# Examples
:::{.example}
## `lib.fileset.trace` usage example

```nix
trace (unions [ ./Makefile ./src ./tests/run.sh ]) null
=>
trace: /home/user/src/myProject
trace: - Makefile (regular)
trace: - src (all files in directory)
trace: - tests
trace:   - run.sh (regular)
null
```

:::
