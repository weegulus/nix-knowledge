+++
name = "nix-lib-debug-tracevalseqn"
description = "lib.debug.traceValSeqN -- A combination of `traceVal` and `traceSeqN`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-debug-tracevalseqn", "lib-tracevalseqn"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.debug.traceValSeqN

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/debug.nix:380` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.traceValSeqN`

noogle: https://noogle.dev/f/lib/debug/traceValSeqN/

A combination of `traceVal` and `traceSeqN`.

# Inputs

`depth`

: 1\. Function argument

`v`

: Value to trace

# Type

```
traceValSeqN :: Int -> a -> a
```

# Examples
:::{.example}
## `lib.debug.traceValSeqN` usage example

```nix
traceValSeqN 2 { a.b.c = 3; }
trace: { a = { b = {…}; }; }
=> { a = { ... }; }
```

:::
