+++
name = "nix-lib-trivial-oldestsupportedrelease"
description = "lib.trivial.oldestSupportedRelease -- The latest release that is supported, at the time of release branch-off, if applicable."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-oldestsupportedrelease"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.oldestSupportedRelease

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:475` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

The latest release that is supported, at the time of release branch-off,
if applicable.

Ideally, out-of-tree modules should be able to evaluate cleanly with all
supported Nixpkgs versions (master, release and old release until EOL).
So if possible, deprecation warnings should take effect only when all
out-of-tree expressions/libs/modules can upgrade to the new way without
losing support for supported Nixpkgs versions.

This release number allows deprecation warnings to be implemented such that
they take effect as soon as the oldest release reaches end of life.
