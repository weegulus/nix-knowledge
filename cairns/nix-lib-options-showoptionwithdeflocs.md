+++
name = "nix-lib-options-showoptionwithdeflocs"
description = "lib.options.showOptionWithDefLocs -- Pretty prints all option definition locations Inputs `option` : The option to pretty print Examples :::{.example} `lib.options.showOptionWithDefLocs` usage example"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-options-showoptionwithdeflocs", "lib-showoptionwithdeflocs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.options.showOptionWithDefLocs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/options.nix:906` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.showOptionWithDefLocs`

noogle: https://noogle.dev/f/lib/options/showOptionWithDefLocs/

Pretty prints all option definition locations

# Inputs

`option`
: The option to pretty print

# Examples
:::{.example}
## `lib.options.showOptionWithDefLocs` usage example

```nix
showOptionWithDefLocs { loc = ["x" "y" ]; files = [ "foo.nix" "bar.nix" ];  }
"x.y, with values defined in:\n  - foo.nix\n  - bar.nix\n"
```

```nix
nix-repl> eval = lib.evalModules {
    modules = [
      {
        options = {
          foo = lib.mkEnableOption "foo";
        };
      }
    ];
  }

nix-repl> lib.options.showOptionWithDefLocs eval.options.foo
"foo, with values defined in:\n  - <unknown-file>\n"
```

:::

# Type

```
showOptionWithDefLocs :: { files :: [String]; loc :: [String]; ... } -> String
```
