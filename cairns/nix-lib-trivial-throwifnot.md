+++
name = "nix-lib-trivial-throwifnot"
description = "lib.trivial.throwIfNot -- Like the `assert b; e` expression, but with a custom error message and without the semicolon."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-throwifnot", "lib-throwifnot"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.throwIfNot

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:982` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.throwIfNot`

noogle: https://noogle.dev/f/lib/trivial/throwIfNot/

Like the `assert b; e` expression, but with a custom error message and
without the semicolon.

If true, return the identity function, `r: r`.

If false, throw the error message.

Calls can be juxtaposed using function application, as `(r: r) a = a`, so
`(r: r) (r: r) a = a`, and so forth.

# Inputs

`cond`

: 1\. Function argument

`msg`

: 2\. Function argument

# Type

```
throwIfNot :: Bool -> String -> a -> (a | Never)
```

# Examples
:::{.example}
## `lib.trivial.throwIfNot` usage example

```nix
throwIfNot (lib.isList overlays) "The overlays argument to nixpkgs must be a list."
lib.foldr (x: throwIfNot (lib.isFunction x) "All overlays passed to nixpkgs must be functions.") (r: r) overlays
pkgs
```

:::
