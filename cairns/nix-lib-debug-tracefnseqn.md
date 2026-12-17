+++
name = "nix-lib-debug-tracefnseqn"
description = "lib.debug.traceFnSeqN -- Trace the input and output of a function `f` named `name`, both down to `depth`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-debug-tracefnseqn", "lib-tracefnseqn"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.debug.traceFnSeqN

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/debug.nix:425` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.traceFnSeqN`

noogle: https://noogle.dev/f/lib/debug/traceFnSeqN/

Trace the input and output of a function `f` named `name`,
both down to `depth`.

This is useful for adding around a function call,
to see the before/after of values as they are transformed.

# Inputs

`depth`

: 1\. Function argument

`name`

: 2\. Function argument

`f`

: 3\. Function argument

`v`

: 4\. Function argument

# Type

```
traceFnSeqN :: Int -> String -> (a -> b) -> a -> b
```

# Examples
:::{.example}
## `lib.debug.traceFnSeqN` usage example

```nix
traceFnSeqN 2 "id" (x: x) { a.b.c = 3; }
trace: { fn = "id"; from = { a.b = {…}; }; to = { a.b = {…}; }; }
=> { a = { ... }; }
```

:::
