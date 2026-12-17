+++
name = "nix-lib-types-addcheck"
description = "lib.types.addCheck -- Augment the given type with an additional type check function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-addcheck"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.addCheck

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:2682` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/types/addCheck/

Augment the given type with an additional type check function.

:::{.warning}
This function has some broken behavior see: [#396021](https://github.com/NixOS/nixpkgs/issues/396021)
Fixing is not trivial, we appreciate any help!
:::

::: {.example}
# Adding a type check

```nix
{
  byte = mkOption {
    description = "An integer between 0 and 255.";
    type = types.addCheck types.int (x: x >= 0 && x <= 255);
  };
}
```
:::
