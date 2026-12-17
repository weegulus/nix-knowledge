+++
name = "nix-lib-trivial-warnifnot"
description = "lib.trivial.warnIfNot -- `warnIfNot` *`condition`* *`message`* *`value`* Like `warnIf`, but negated: warn if the first argument is `false`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-warnifnot", "lib-warnifnot"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.warnIfNot

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:941` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.warnIfNot`

noogle: https://noogle.dev/f/lib/trivial/warnIfNot/

`warnIfNot` *`condition`* *`message`* *`value`*

Like `warnIf`, but negated: warn if the first argument is `false`.

# Inputs

*`condition`*

: `false` to trigger the warning before continuing with `val`.

*`message`*

: Warning message to print before evaluating *`value`*.

*`value`*

: Value to return as-is.

# Type

```
warnIfNot :: Bool -> String -> a -> a
```
