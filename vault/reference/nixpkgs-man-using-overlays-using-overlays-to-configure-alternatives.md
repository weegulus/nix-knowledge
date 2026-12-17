---
source: cairns/nixpkgs-man-using-overlays-using-overlays-to-configure-alternatives.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-using-overlays-using-overlays-to-configure-alternatives

> nixpkgs manual, using/overlays.chapter.md: Using overlays to configure alternatives -- Certain software packages have different implementations of the same interface.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/using/overlays.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-overlays-alternatives

## Using overlays to configure alternatives {#sec-overlays-alternatives}

Certain software packages have different implementations of the same interface. Other distributions have functionality to switch between these. For example, Debian provides [DebianAlternatives](https://wiki.debian.org/DebianAlternatives).  Nixpkgs has what we call `alternatives`, which are configured through overlays.

## Related cairns

- [[nix-reference]]
