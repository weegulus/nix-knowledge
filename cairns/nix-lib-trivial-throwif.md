+++
name = "nix-lib-trivial-throwif"
description = "lib.trivial.throwIf -- Like `throwIfNot`, but negated (throw if the first argument is `true`)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-throwif", "lib-throwif"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.throwIf

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:1003` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.throwIf`

noogle: https://noogle.dev/f/lib/trivial/throwIf/

Like `throwIfNot`, but negated (throw if the first argument is `true`).

# Inputs

`cond`

: 1\. Function argument

`msg`

: 2\. Function argument

# Type

```
throwIf :: Bool -> String -> a -> (a | Never)
```
