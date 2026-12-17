---
source: cairns/nix-lib-debug-traceseq.md
tags: [nix-ref-generated, nix-ref-lib, lib-debug-traceseq, lib-traceseq]
type: reference
status: active
verified: 2026-12-08
---

> lib.debug.traceSeq -- `builtins.trace`, but the value is `builtins.deepSeq`ed first.

# lib.debug.traceSeq

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/debug.nix:179` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.traceSeq`

noogle: https://noogle.dev/f/lib/debug/traceSeq/

`builtins.trace`, but the value is `builtins.deepSeq`ed first.

# Inputs

`x`

: The value to trace

`y`

: The value to return

# Type

```
traceSeq :: a -> b -> b
```

# Examples
:::{.example}
## `lib.debug.traceSeq` usage example

```nix
trace { a.b.c = 3; } null
trace: { a = <thunk>; }
=> null
traceSeq { a.b.c = 3; } null
trace: { a = { b = { c = 3; }; }; }
=> null
```

:::

## Related cairns

- [[nix-reference]]
