+++
name = "nix-lib-debug-tracevalseq"
description = "lib.debug.traceValSeq -- A combination of `traceVal` and `traceSeq`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-debug-tracevalseq", "lib-tracevalseq"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.debug.traceValSeq

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/debug.nix:307` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.traceValSeq`

noogle: https://noogle.dev/f/lib/debug/traceValSeq/

A combination of `traceVal` and `traceSeq`.

# Inputs

`v`

: Value to trace

# Type

```
traceValSeq :: a -> a
```

# Examples
:::{.example}
## `lib.debug.traceValSeq` usage example

```nix
traceValSeq { a.b.c = 3; }
trace: { a = { b = { c = 3; }; }; }
=> { a = { ... }; }
```

:::
