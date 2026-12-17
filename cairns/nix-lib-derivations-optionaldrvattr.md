+++
name = "nix-lib-derivations-optionaldrvattr"
description = "lib.derivations.optionalDrvAttr -- Conditionally set a derivation attribute."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-derivations-optionaldrvattr", "lib-optionaldrvattr"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.derivations.optionalDrvAttr

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/derivations.nix:219` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.optionalDrvAttr`

noogle: https://noogle.dev/f/lib/derivations/optionalDrvAttr/

Conditionally set a derivation attribute.

Because `mkDerivation` sets `__ignoreNulls = true`, a derivation
attribute set to `null` will not impact the derivation output hash.
Thus, this function passes through its `value` argument if the `cond`
is `true`, but returns `null` if not.

# Inputs

`cond`

: Condition

`value`

: Attribute value

# Type

```
optionalDrvAttr :: Bool -> a -> (a | Null)
```

# Examples
:::{.example}
## `lib.derivations.optionalDrvAttr` usage example

```nix
(stdenv.mkDerivation {
  name = "foo";
  x = optionalDrvAttr true 1;
  y = optionalDrvAttr false 1;
}).drvPath == (stdenv.mkDerivation {
  name = "foo";
  x = 1;
}).drvPath
=> true
```

:::
