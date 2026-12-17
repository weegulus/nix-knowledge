+++
name = "nix-lib-types-raw"
description = "lib.types.raw -- A type which doesn't do any checking, merging or nested evaluation."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-raw"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.raw

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:438` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

A type which doesn't do any checking, merging or nested evaluation. It
accepts a single arbitrary value that is not recursed into, making it
useful for values coming from outside the module system, such as package
sets or arbitrary data. Options of this type are still evaluated according
to priorities and conditionals, so `mkForce`, `mkIf` and co. still work on
the option value itself, but not for any value nested within it. This type
should only be used when checking, merging and nested evaluation are not
desirable.
