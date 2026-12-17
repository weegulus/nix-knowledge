+++
name = "nix-lib-debug-traceif"
description = "lib.debug.traceIf -- Conditionally trace the supplied message, based on a predicate."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-debug-traceif", "lib-traceif"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.debug.traceIf

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/debug.nix:78` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.traceIf`

noogle: https://noogle.dev/f/lib/debug/traceIf/

Conditionally trace the supplied message, based on a predicate.

# Inputs

`pred`

: Predicate to check

`msg`

: Message that should be traced

`x`

: Value to return

# Type

```
traceIf :: Bool -> String -> a -> a
```

# Examples
:::{.example}
## `lib.debug.traceIf` usage example

```nix
traceIf true "hello" 3
trace: hello
=> 3
```

:::
