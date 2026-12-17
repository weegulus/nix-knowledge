+++
name = "nix-lib-types-nullor"
description = "lib.types.nullOr -- `types.nullOr` *`t`* `null` or type *`t`*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-nullor"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.nullOr

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:1776` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/types/nullOr/

`types.nullOr` *`t`*

`null` or type *`t`*. Multiple definitions are merged according to
type *`t`*.

This is mostly equivalent to `either (enum [ null ]) t`, but `nullOr` provides a `null` fallback for attribute values with `mkIf false` definitions in `lazyAttrsOf (nullOr t)`, whereas `either` would throw an error when the attribute is accessed.
