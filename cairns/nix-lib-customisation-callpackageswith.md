+++
name = "nix-lib-customisation-callpackageswith"
description = "lib.customisation.callPackagesWith -- Like `callPackage`, but for a function that returns an attribute set of derivations."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-customisation-callpackageswith", "lib-callpackageswith"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.customisation.callPackagesWith

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/customisation.nix:361` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.callPackagesWith`

noogle: https://noogle.dev/f/lib/customisation/callPackagesWith/

Like `callPackage`, but for a function that returns an attribute
set of derivations. The override function is added to the
individual attributes.

# Inputs

`autoArgs`

: 1\. Function argument

`fn`

: 2\. Function argument

`args`

: 3\. Function argument

# Type

```
callPackagesWith :: AttrSet -> ((AttrSet -> AttrSet) | Path) -> AttrSet -> AttrSet
```
