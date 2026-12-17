+++
name = "nix-lib-trivial-isinoldestrelease"
description = "lib.trivial.isInOldestRelease -- Whether a feature is supported in all supported releases (at the time of release branch-off, if applicable)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-isinoldestrelease", "lib-isinoldestrelease", "lib-oldestsupportedreleaseisatleast", "lib-trivial-oldestsupportedreleaseisatleast"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.isInOldestRelease

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:490` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.isInOldestRelease`, `lib.oldestSupportedReleaseIsAtLeast`, `lib.trivial.oldestSupportedReleaseIsAtLeast`

noogle: https://noogle.dev/f/lib/trivial/isInOldestRelease/

Whether a feature is supported in all supported releases (at the time of
release branch-off, if applicable). See `oldestSupportedRelease`.

# Inputs

`release`

: Release number of feature introduction as an integer, e.g. 2111 for 21.11.
Set it to the upcoming release, matching the nixpkgs/.version file.
