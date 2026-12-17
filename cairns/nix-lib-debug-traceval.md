+++
name = "nix-lib-debug-traceval"
description = "lib.debug.traceVal -- Trace the supplied value and return it."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-debug-traceval", "lib-traceval"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.debug.traceVal

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/debug.nix:143` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.traceVal`

noogle: https://noogle.dev/f/lib/debug/traceVal/

Trace the supplied value and return it.

# Inputs

`x`

: Value to trace and return

# Type

```
traceVal :: a -> a
```

# Examples
:::{.example}
## `lib.debug.traceVal` usage example

```nix
traceVal 42
# trace: 42
=> 42
```

:::
