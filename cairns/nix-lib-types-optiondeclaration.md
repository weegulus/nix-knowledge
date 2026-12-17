+++
name = "nix-lib-types-optiondeclaration"
description = "lib.types.optionDeclaration -- The type of a module system option declaration, as created by `lib.mkOption`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-optiondeclaration"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.optionDeclaration

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:2096` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

The type of a module system option declaration, as created by `lib.mkOption`.
This allows an option to hold another option declaration as its value, which
can then be spliced into a module's `options` attrset. Note that this only
accepts option declarations, not evaluated options (i.e. options that have
been processed by `evalModules` and have a `value` field).

::: {.warning}
Use of this type is a form of metaprogramming that makes modules harder
to reason about, since options and their types become dynamic values
rather than statically declared structure. Prefer conventional module
patterns where possible, and only reach for `types.optionDeclaration` when the
added complexity is justified.
:::
