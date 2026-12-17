+++
name = "nix-lib-trivial-const"
description = "lib.trivial.const -- The constant function Ignores the second argument."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-const", "lib-const"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.const

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:98` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.const`

noogle: https://noogle.dev/f/lib/trivial/const/

The constant function

Ignores the second argument. If called with only one argument,
constructs a function that always returns a static value.

# Inputs

`x`

: Value to return

`y`

: Value to ignore

# Type

```
const :: a -> b -> a
```

# Examples
:::{.example}
## `lib.trivial.const` usage example

```nix
let f = const 5; in f 10
=> 5
```

:::
