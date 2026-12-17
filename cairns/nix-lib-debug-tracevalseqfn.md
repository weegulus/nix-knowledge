+++
name = "nix-lib-debug-tracevalseqfn"
description = "lib.debug.traceValSeqFn -- A combination of `traceVal` and `traceSeq` that applies a provided function to the value to be traced after `deepSeq`ing it."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-debug-tracevalseqfn", "lib-tracevalseqfn"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.debug.traceValSeqFn

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/debug.nix:278` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.traceValSeqFn`

noogle: https://noogle.dev/f/lib/debug/traceValSeqFn/

A combination of `traceVal` and `traceSeq` that applies a
provided function to the value to be traced after `deepSeq`ing
it.

# Inputs

`f`

: Function to apply

`v`

: Value to trace

# Type

```
traceValSeqFn :: (a -> b) -> a -> a
```

# Examples
:::{.example}
## `lib.debug.traceValSeqFn` usage example

```nix
traceValSeqFn (v: v // { d = "foo";}) { a.b.c = 3; }
trace: { a = { b = { c = 3; }; }; d = "foo"; }
=> { a = { ... }; }

:::
