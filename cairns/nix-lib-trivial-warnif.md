+++
name = "nix-lib-trivial-warnif"
description = "lib.trivial.warnIf -- `warnIf` *`condition`* *`message`* *`value`* Like `warn`, but only warn when the first argument is `true`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-warnif", "lib-warnif"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.warnIf

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:914` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.warnIf`

noogle: https://noogle.dev/f/lib/trivial/warnIf/

`warnIf` *`condition`* *`message`* *`value`*

Like `warn`, but only warn when the first argument is `true`.

# Inputs

*`condition`* (Boolean)

: `true` to trigger the warning before continuing with *`value`*.

*`message`* (String)

: Warning message to print before evaluating

*`value`* (any value)

: Value to return as-is.

# Type

```
warnIf :: Bool -> String -> a -> a
```
