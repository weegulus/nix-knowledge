+++
name = "nix-lib-debug-tracevalfn"
description = "lib.debug.traceValFn -- Trace the supplied value after applying a function to it, and return the original value."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-debug-tracevalfn", "lib-tracevalfn"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.debug.traceValFn

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/debug.nix:114` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.traceValFn`

noogle: https://noogle.dev/f/lib/debug/traceValFn/

Trace the supplied value after applying a function to it, and
return the original value.

# Inputs

`f`

: Function to apply

`x`

: Value to trace and return

# Type

```
traceValFn :: (a -> b) -> a -> a
```

# Examples
:::{.example}
## `lib.debug.traceValFn` usage example

```nix
traceValFn (v: "mystring ${v}") "foo"
trace: mystring foo
=> "foo"
```

:::
