+++
name = "nix-lib-types-attrs"
description = "lib.types.attrs -- A free-form attribute set."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-attrs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.attrs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:848` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

A free-form attribute set.

::: {.warning}
This type will be deprecated in the future because it doesn't
recurse into attribute sets, silently drops earlier attribute
definitions, and doesn't discharge `lib.mkDefault`, `lib.mkIf`
and co. For allowing arbitrary attribute sets, prefer
`types.attrsOf types.anything` instead which doesn't have these
problems.
:::
