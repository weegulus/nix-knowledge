+++
name = "nix-lib-customisation-makeoverridable"
description = "lib.customisation.makeOverridable -- `makeOverridable` takes a function from attribute set to attribute set and injects `override` attribute which can be used to override arguments of the function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-customisation-makeoverridable", "lib-makeoverridable"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.customisation.makeOverridable

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/customisation.nix:151` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.makeOverridable`

noogle: https://noogle.dev/f/lib/customisation/makeOverridable/

`makeOverridable` takes a function from attribute set to attribute set and
injects `override` attribute which can be used to override arguments of
the function.

Please refer to  documentation on [`<pkg>.overrideDerivation`](#sec-pkg-overrideDerivation) to learn about `overrideDerivation` and caveats
related to its use.

# Inputs

`f`

: 1\. Function argument

# Type

```
makeOverridable :: (AttrSet -> a) -> AttrSet -> a
```

# Examples
:::{.example}
## `lib.customisation.makeOverridable` usage example

```nix
nix-repl> x = {a, b}: { result = a + b; }

nix-repl> y = lib.makeOverridable x { a = 1; b = 2; }

nix-repl> y
{ override = «lambda»; overrideDerivation = «lambda»; result = 3; }

nix-repl> y.override { a = 10; }
{ override = «lambda»; overrideDerivation = «lambda»; result = 12; }
```

:::
