+++
name = "nix-lib-fixedpoints-converge"
description = "lib.fixedPoints.converge -- Returns the fixpoint that `f` converges to when called iteratively, starting with the input `x`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-fixedpoints-converge", "lib-converge"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.fixedPoints.converge

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/fixed-points.nix:152` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.converge`

noogle: https://noogle.dev/f/lib/fixedPoints/converge/

Returns the fixpoint that `f` converges to when called iteratively, starting
with the input `x`.

```
nix-repl> converge (x: x / 2) 16
0
```

# Inputs

`f`

: 1\. Function argument

`x`

: 2\. Function argument

# Type

```
converge :: (a -> a) -> a -> a
```
