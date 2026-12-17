+++
name = "nix-lib-trivial-tofunction"
description = "lib.trivial.toFunction -- Turns any non-callable values into constant functions."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-tofunction", "lib-tofunction"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.toFunction

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:1236` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.toFunction`

noogle: https://noogle.dev/f/lib/trivial/toFunction/

Turns any non-callable values into constant functions.
Returns callable values as is.

# Inputs

`v`

: Any value

# Examples
:::{.example}
## `lib.trivial.toFunction` usage example

```nix
nix-repl> lib.toFunction 1 2
1

nix-repl> lib.toFunction (x: x + 1) 2
3
```

:::
