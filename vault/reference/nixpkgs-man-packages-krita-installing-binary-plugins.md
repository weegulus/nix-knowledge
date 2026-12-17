---
source: cairns/nixpkgs-man-packages-krita-installing-binary-plugins.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-krita-installing-binary-plugins

> nixpkgs manual, packages/krita.section.md: Installing binary plugins -- You can choose what plugins are added to Krita by overriding the `binaryPlugins` attribute.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/krita.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#krita-install-binary-plugins

### Installing binary plugins {#krita-install-binary-plugins}

You can choose what plugins are added to Krita by overriding the
`binaryPlugins` attribute.

If you want to add plugins instead of replacing, you can read the
list of previous plugins via `pkgs.krita.binaryPlugins`:

```nix
(pkgs.krita.override (old: {
  binaryPlugins = old.binaryPlugins ++ [ your-plugin ];
}))
```

## Related cairns

- [[nix-reference]]
