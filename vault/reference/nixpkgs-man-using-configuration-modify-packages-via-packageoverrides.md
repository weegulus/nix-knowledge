---
source: cairns/nixpkgs-man-using-configuration-modify-packages-via-packageoverrides.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-using-configuration-modify-packages-via-packageoverrides

> nixpkgs manual, using/configuration.chapter.md: Modify packages via `packageOverrides` -- You can define a function called `packageOverrides` in your local `~/.config/nixpkgs/config.nix` to override Nix packages.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/using/configuration.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-modify-via-packageOverrides

## Modify packages via `packageOverrides` {#sec-modify-via-packageOverrides}

You can define a function called `packageOverrides` in your local `~/.config/nixpkgs/config.nix` to override Nix packages. It must be a function that takes pkgs as an argument and returns a modified set of packages.

```nix
{
  packageOverrides = pkgs: rec {
    foo = pkgs.foo.override {
      # ...
    };
  };
}
```

## Related cairns

- [[nix-reference]]
