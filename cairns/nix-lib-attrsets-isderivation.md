+++
name = "nix-lib-attrsets-isderivation"
description = "lib.attrsets.isDerivation -- Check whether the argument is a derivation."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-isderivation", "lib-isderivation"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.isDerivation

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1414` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.isDerivation`

noogle: https://noogle.dev/f/lib/attrsets/isDerivation/

Check whether the argument is a derivation. Any set with
`{ type = "derivation"; }` counts as a derivation.

# Inputs

`value`

: Value to check.

# Type

```
isDerivation :: Any -> Bool
```

# Examples
:::{.example}
## `lib.attrsets.isDerivation` usage example

```nix
nixpkgs = import <nixpkgs> {}
isDerivation nixpkgs.ruby
=> true
isDerivation "foobar"
=> false
```

:::
