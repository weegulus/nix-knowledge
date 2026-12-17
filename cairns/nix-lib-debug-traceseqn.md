+++
name = "nix-lib-debug-traceseqn"
description = "lib.debug.traceSeqN -- Like `traceSeq`, but only evaluate down to depth n."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-debug-traceseqn", "lib-traceseqn"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.debug.traceSeqN

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/debug.nix:218` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.traceSeqN`

noogle: https://noogle.dev/f/lib/debug/traceSeqN/

Like `traceSeq`, but only evaluate down to depth n.
This is very useful because lots of `traceSeq` usages
lead to an infinite recursion.

# Inputs

`depth`

: 1\. Function argument

`x`

: 2\. Function argument

`y`

: 3\. Function argument

# Type

```
traceSeqN :: Int -> a -> b -> b
```

# Examples
:::{.example}
## `lib.debug.traceSeqN` usage example

```nix
traceSeqN 2 { a.b.c = 3; } null
trace: { a = { b = {…}; }; }
=> null
```

:::
