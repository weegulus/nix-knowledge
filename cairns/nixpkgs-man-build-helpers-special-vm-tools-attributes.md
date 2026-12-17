+++
name = "nixpkgs-man-build-helpers-special-vm-tools-attributes"
description = "nixpkgs manual, build-helpers/special/vm-tools.section.md: Attributes -- * `size`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/vm-tools.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#vm-tools-createEmptyImage-attributes

### Attributes {#vm-tools-createEmptyImage-attributes}

* `size`. The disk size, in MiB.
* `fullName`. Name that will be written to `${destination}/nix-support/full-name`.
* `destination` (optional, default `$out`). Where to write the image files.
