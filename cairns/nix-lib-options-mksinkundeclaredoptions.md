+++
name = "nix-lib-options-mksinkundeclaredoptions"
description = "lib.options.mkSinkUndeclaredOptions -- This option accepts arbitrary definitions, but it does not produce an option value."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-options-mksinkundeclaredoptions", "lib-mksinkundeclaredoptions"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.options.mkSinkUndeclaredOptions

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/options.nix:361` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mkSinkUndeclaredOptions`

noogle: https://noogle.dev/f/lib/options/mkSinkUndeclaredOptions/

This option accepts arbitrary definitions, but it does not produce an option value.

This is useful for sharing a module across different module sets
without having to implement similar features as long as the
values of the options are not accessed.

# Inputs

`attrs`

: Attribute set whose attributes override the argument to `mkOption`.
