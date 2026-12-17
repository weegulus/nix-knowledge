+++
name = "nix-lib-customisation-overridederivation"
description = "lib.customisation.overrideDerivation -- `overrideDerivation drv f` takes a derivation (i.e., the result of a call to the builtin function `derivation`) and returns a new derivation in which the attributes of the original are overridden a..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-customisation-overridederivation", "lib-overridederivation"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.customisation.overrideDerivation

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/customisation.nix:98` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.overrideDerivation`

noogle: https://noogle.dev/f/lib/customisation/overrideDerivation/

`overrideDerivation drv f` takes a derivation (i.e., the result
of a call to the builtin function `derivation`) and returns a new
derivation in which the attributes of the original are overridden
according to the function `f`.  The function `f` is called with
the original derivation attributes.

`overrideDerivation` allows certain "ad-hoc" customisation
scenarios (e.g. in ~/.config/nixpkgs/config.nix).  For instance,
if you want to "patch" the derivation returned by a package
function in Nixpkgs to build another version than what the
function itself provides.

For another application, see build-support/vm, where this
function is used to build arbitrary derivations inside a QEMU
virtual machine.

Note that in order to preserve evaluation errors, the new derivation's
outPath depends on the old one's, which means that this function cannot
be used in circular situations when the old derivation also depends on the
new one.

You should in general prefer `drv.overrideAttrs` over this function;
see the nixpkgs manual for more information on overriding.

# Inputs

`drv`

: 1\. Function argument

`f`

: 2\. Function argument

# Type

```
overrideDerivation :: Derivation -> ( Derivation -> AttrSet ) -> Derivation
```

# Examples
:::{.example}
## `lib.customisation.overrideDerivation` usage example

```nix
mySed = overrideDerivation pkgs.gnused (oldAttrs: {
  name = "sed-4.2.2-pre";
  src = fetchurl {
    url = "ftp://alpha.gnu.org/gnu/sed/sed-4.2.2-pre.tar.bz2";
    hash = "sha256-MxBJRcM2rYzQYwJ5XKxhXTQByvSg5jZc5cSHEZoB2IY=";
  };
  patches = [];
});
```

:::
