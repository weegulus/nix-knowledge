---
source: cairns/nixpkgs-man-packages-kakoune.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-kakoune

> nixpkgs manual, packages/kakoune.section.md: Kakoune -- Kakoune can be built to autoload plugins:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/kakoune.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-kakoune

# Kakoune {#sec-kakoune}

Kakoune can be built to autoload plugins:

```nix
(kakoune.override { plugins = with pkgs.kakounePlugins; [ parinfer-rust ]; })
```

## Related cairns

- [[nix-reference]]
