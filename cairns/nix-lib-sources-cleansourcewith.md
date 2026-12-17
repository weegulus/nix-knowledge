+++
name = "nix-lib-sources-cleansourcewith"
description = "lib.sources.cleanSourceWith -- Like `builtins.filterSource`, except it will compose with itself, allowing you to chain multiple calls together without any intermediate copies being put in the nix store."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-sources-cleansourcewith", "lib-cleansourcewith"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.sources.cleanSourceWith

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/sources.nix:147` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.cleanSourceWith`

noogle: https://noogle.dev/f/lib/sources/cleanSourceWith/

Like `builtins.filterSource`, except it will compose with itself,
allowing you to chain multiple calls together without any
intermediate copies being put in the nix store.

# Examples
:::{.example}
## `cleanSourceWith` usage example

```nix
lib.cleanSourceWith {
  filter = f;
  src = lib.cleanSourceWith {
    filter = g;
    src = ./.;
  };
}
# Succeeds!

builtins.filterSource f (builtins.filterSource g ./.)
# Fails!
```

:::
