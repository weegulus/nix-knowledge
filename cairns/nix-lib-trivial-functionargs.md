+++
name = "nix-lib-trivial-functionargs"
description = "lib.trivial.functionArgs -- Extract the expected function arguments from a function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-functionargs", "lib-functionargs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.functionArgs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:1105` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.functionArgs`

noogle: https://noogle.dev/f/lib/trivial/functionArgs/

Extract the expected function arguments from a function.
This works both with nix-native `{ a, b ? foo, ... }:` style
functions and functions with args set with `setFunctionArgs`. It
has the same return type and semantics as `builtins.functionArgs`.

# Inputs

`f`

: 1\. Function argument

# Type

```
functionArgs : (a -> b) -> { [String] :: Bool }
```
