+++
name = "nix-lib-trivial-setfunctionargs"
description = "lib.trivial.setFunctionArgs -- Add metadata about expected function arguments to a function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-setfunctionargs", "lib-setfunctionargs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.setFunctionArgs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:1081` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.setFunctionArgs`

noogle: https://noogle.dev/f/lib/trivial/setFunctionArgs/

Add metadata about expected function arguments to a function.
The metadata should match the format given by
builtins.functionArgs, i.e. a set from expected argument to a bool
representing whether that argument has a default or not.

This function is necessary because you can't dynamically create a
function of the `{ a, b ? foo, ... }:` format, but some facilities
like `callPackage` expect to be able to query expected arguments.

# Inputs

`f`

: 1\. Function argument

`args`

: 2\. Function argument

# Type

```
setFunctionArgs : (a -> b) -> { [String] :: Bool } -> (a -> b)
```
