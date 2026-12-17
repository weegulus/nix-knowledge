---
source: cairns/nix-lib-options-mkenableoption.md
tags: [nix-ref-generated, nix-ref-lib, lib-options-mkenableoption, lib-mkenableoption]
type: reference
status: active
verified: 2026-12-08
---

> lib.options.mkEnableOption -- Creates an option declaration with a default value of `false`, and can be defined to `true`.

# lib.options.mkEnableOption

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/options.nix:187` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mkEnableOption`

noogle: https://noogle.dev/f/lib/options/mkEnableOption/

Creates an option declaration with a default value of `false`, and can be defined to `true`.

# Inputs

`name`

: Name for the created option

# Examples
:::{.example}
## `lib.options.mkEnableOption` usage example

```nix
# module
let
  eval = lib.evalModules {
    modules = [
      {
        options.foo.enable = mkEnableOption "foo";

        config.foo.enable = true;
      }
    ];
  };
in
eval.config
=> { foo.enable = true; }
```

:::

## Related cairns

- [[nix-reference]]
