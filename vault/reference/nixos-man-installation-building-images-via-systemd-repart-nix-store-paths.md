---
source: cairns/nixos-man-installation-building-images-via-systemd-repart-nix-store-paths.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-installation-building-images-via-systemd-repart-nix-store-paths

> NixOS manual, installation/building-images-via-systemd-repart.chapter.md: Nix Store Paths -- If you want to rewrite Nix store paths, e.g., to remove the `/nix/store` prefix or to nest it below a parent path, you can do that through the `nixStorePrefi...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/installation/building-images-via-systemd-repart.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-image-repart-store-paths

## Nix Store Paths {#sec-image-repart-store-paths}

If you want to rewrite Nix store paths, e.g., to remove the `/nix/store` prefix
or to nest it below a parent path, you can do that through the
`nixStorePrefix` option.

## Related cairns

- [[nix-reference]]
