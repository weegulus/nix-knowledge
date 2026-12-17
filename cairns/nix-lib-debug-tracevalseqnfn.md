+++
name = "nix-lib-debug-tracevalseqnfn"
description = "lib.debug.traceValSeqNFn -- A combination of `traceVal` and `traceSeqN` that applies a provided function to the value to be traced."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-debug-tracevalseqnfn", "lib-tracevalseqnfn"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.debug.traceValSeqNFn

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/debug.nix:345` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.traceValSeqNFn`

noogle: https://noogle.dev/f/lib/debug/traceValSeqNFn/

A combination of `traceVal` and `traceSeqN` that applies a
provided function to the value to be traced.

# Inputs

`f`

: Function to apply

`depth`

: 2\. Function argument

`v`

: Value to trace

# Type

```
traceValSeqNFn :: (a -> b) -> Int -> a -> a
```

# Examples
:::{.example}
## `lib.debug.traceValSeqNFn` usage example

```nix
traceValSeqNFn (v: v // { d = "foo";}) 2 { a.b.c = 3; }
trace: { a = { b = {…}; }; d = "foo"; }
=> { a = { ... }; }
```

:::
