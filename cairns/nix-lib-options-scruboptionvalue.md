+++
name = "nix-lib-options-scruboptionvalue"
description = "lib.options.scrubOptionValue -- This function recursively removes all derivation attributes from `x` except for the `name` attribute."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-options-scruboptionvalue", "lib-scruboptionvalue"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.options.scrubOptionValue

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/options.nix:646` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.scrubOptionValue`

noogle: https://noogle.dev/f/lib/options/scrubOptionValue/

This function recursively removes all derivation attributes from
`x` except for the `name` attribute.

This is to make the generation of `options.xml` much more
efficient: the XML representation of derivations is very large
(on the order of megabytes) and is not actually used by the
manual generator.

This function was made obsolete by `renderOptionValue` and is kept for
compatibility with out-of-tree code.

# Inputs

`x`

: 1\. Function argument
