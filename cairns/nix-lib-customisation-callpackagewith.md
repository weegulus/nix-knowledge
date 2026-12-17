+++
name = "nix-lib-customisation-callpackagewith"
description = "lib.customisation.callPackageWith -- Call the package function in the file `fn` with the required arguments automatically."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-customisation-callpackagewith", "lib-callpackagewith"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.customisation.callPackageWith

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/customisation.nix:271` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.callPackageWith`

noogle: https://noogle.dev/f/lib/customisation/callPackageWith/

Call the package function in the file `fn` with the required
arguments automatically.  The function is called with the
arguments `args`, but any missing arguments are obtained from
`autoArgs`.  This function is intended to be partially
parameterised, e.g.,

  ```nix
  callPackage = callPackageWith pkgs;
  pkgs = {
    libfoo = callPackage ./foo.nix { };
    libbar = callPackage ./bar.nix { };
  };
  ```

If the `libbar` function expects an argument named `libfoo`, it is
automatically passed as an argument.  Overrides or missing
arguments can be supplied in `args`, e.g.

  ```nix
  libbar = callPackage ./bar.nix {
    libfoo = null;
    enableX11 = true;
  };
  ```

<!-- TODO: Apply "Example:" tag to the examples above -->

# Inputs

`autoArgs`

: 1\. Function argument

`fn`

: 2\. Function argument

`args`

: 3\. Function argument

# Type

```
callPackageWith :: AttrSet -> ((AttrSet -> a) | Path) -> AttrSet -> a
```
