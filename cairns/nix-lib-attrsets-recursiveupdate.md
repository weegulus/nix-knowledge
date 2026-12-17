+++
name = "nix-lib-attrsets-recursiveupdate"
description = "lib.attrsets.recursiveUpdate -- A recursive variant of the update operator `//`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-recursiveupdate", "lib-recursiveupdate"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.recursiveUpdate

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1760` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.recursiveUpdate`

noogle: https://noogle.dev/f/lib/attrsets/recursiveUpdate/

A recursive variant of the update operator `//`.  The recursion
stops when one of the attribute values is not an attribute set,
in which case the right hand side value takes precedence over the
left hand side value.

# Inputs

`lhs`

: Left attribute set of the merge.

`rhs`

: Right attribute set of the merge.

# Type

```
recursiveUpdate :: AttrSet -> AttrSet -> AttrSet
```

# Examples
:::{.example}
## `lib.attrsets.recursiveUpdate` usage example

```nix
recursiveUpdate {
  boot.loader.grub.enable = true;
  boot.loader.grub.device = "/dev/hda";
} {
  boot.loader.grub.device = "";
}

returns: {
  boot.loader.grub.enable = true;
  boot.loader.grub.device = "";
}
```

:::
