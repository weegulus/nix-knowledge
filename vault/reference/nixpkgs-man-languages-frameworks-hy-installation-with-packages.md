---
source: cairns/nixpkgs-man-languages-frameworks-hy-installation-with-packages.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-hy-installation-with-packages

> nixpkgs manual, languages-frameworks/hy.section.md: Installation with packages -- Creating a `hy` derivation with custom `python` packages is really simple and similar to the way that python does it.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/hy.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#installation-with-packages

### Installation with packages {#installation-with-packages}

Creating a `hy` derivation with custom `python` packages is really simple and similar to the way that python does it. The attribute `hy` provides the function `withPackages` that creates a custom `hy` derivation with specified packages.

For example, if you want to create a shell with `matplotlib` and `numpy`, you can do it like so:

```ShellSession
$ nix-shell -p "hy.withPackages (ps: with ps; [ numpy matplotlib ])"
```

Or if you want to extend your `configuration.nix`:
```nix
{
  # ...

  environment.systemPackages = with pkgs; [
    (hy.withPackages (
      py-packages: with py-packages; [
        numpy
        matplotlib
      ]
    ))
  ];
}
```

## Related cairns

- [[nix-reference]]
