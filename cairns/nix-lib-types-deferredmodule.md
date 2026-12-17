+++
name = "nix-lib-types-deferredmodule"
description = "lib.types.deferredModule -- Whereas `submodule` represents an option tree, `deferredModule` represents a module value, such as a module file or a configuration."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-deferredmodule"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.deferredModule

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:2037` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

Whereas `submodule` represents an option tree, `deferredModule` represents
a module value, such as a module file or a configuration.

It can be set multiple times.

Module authors can use its value in `imports`, in `submoduleWith`'s `modules`
or in `evalModules`' `modules` parameter, among other places.

Note that `imports` must be evaluated before the module fixpoint. Because
of this, deferred modules can only be imported into "other" fixpoints, such
as submodules.

One use case for this type is the type of a "default" module that allow the
user to affect all submodules in an `attrsOf submodule` at once. This is
more convenient and discoverable than expecting the module user to
type-merge with the `attrsOf submodule` option.
