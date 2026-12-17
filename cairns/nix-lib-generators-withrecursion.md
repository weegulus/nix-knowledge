+++
name = "nix-lib-generators-withrecursion"
description = "lib.generators.withRecursion -- Recurses through a `Value` limited to a certain depth."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-generators-withrecursion"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.generators.withRecursion

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/generators.nix:487` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/generators/withRecursion/

Recurses through a `Value` limited to a certain depth. (`depthLimit`)

If the depth is exceeded, an error is thrown, unless `throwOnDepthLimit` is set to `false`.

# Inputs

Structured function argument

: depthLimit (required)
  : If this option is not null, the given value will stop evaluating at a certain depth

: throwOnDepthLimit (optional, default: `true`)
  : If this option is true, an error will be thrown, if a certain given depth is exceeded

Value
: The value to be evaluated recursively
