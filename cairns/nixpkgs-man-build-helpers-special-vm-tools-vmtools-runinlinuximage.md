+++
name = "nixpkgs-man-build-helpers-special-vm-tools-vmtools-runinlinuximage"
description = "nixpkgs manual, build-helpers/special/vm-tools.section.md: `vmTools.runInLinuxImage` -- Like , but instead of using `stdenv` from the Nix store, run the build using the tools provided by `/bin`, `/usr/bin`, etc."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/vm-tools.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#vm-tools-runInLinuxImage

## `vmTools.runInLinuxImage` {#vm-tools-runInLinuxImage}

Like [](#vm-tools-runInLinuxVM), but instead of using `stdenv` from the Nix store, run the build using the tools provided by `/bin`, `/usr/bin`, etc. from the specified filesystem image, which typically is a filesystem containing a [FHS](https://en.wikipedia.org/wiki/Filesystem_Hierarchy_Standard)-based Linux distribution.
