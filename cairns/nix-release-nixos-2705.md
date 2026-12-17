+++
name = "nix-release-nixos-2705"
description = "NixOS release notes 2705 -- Highlights <!-- To avoid merge conflicts, consider adding your item at an arbitrary place in the list instead."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-2705"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 27.05 ("Axolotl", 2027.05/??)

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/release-notes/rl-2705.section.md`

# Release 27.05 ("Axolotl", 2027.05/??) {#sec-release-27.05}

## Highlights {#sec-release-27.05-highlights}

<!-- To avoid merge conflicts, consider adding your item at an arbitrary place in the list instead. -->

- Create the first release note entry in this section!

## New Modules {#sec-release-27.05-new-modules}

<!-- To avoid merge conflicts, consider adding your item at an arbitrary place in the list instead. -->

- Create the first release note entry in this section!

## Backward Incompatibilities {#sec-release-27.05-incompatibilities}

<!-- To avoid merge conflicts, consider adding your item at an arbitrary place in the list instead. -->

- [](#opt-services.mealie.settings) has a proper type now:
  - Booleans are coerced to `"true"` and `"false"` instead of `"1"` and `""`.
  - Values other than booleans, ints, strings, paths or packages will be rejected.
  - `null` values now unset the value instead of producing an empty string.

## Other Notable Changes {#sec-release-27.05-notable-changes}

<!-- To avoid merge conflicts, consider adding your item at an arbitrary place in the list instead. -->

- Create the first release note entry in this section!
