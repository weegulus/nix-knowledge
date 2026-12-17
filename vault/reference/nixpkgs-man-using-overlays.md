---
source: cairns/nixpkgs-man-using-overlays.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-using-overlays

> nixpkgs manual, using/overlays.chapter.md: Overlays -- This chapter describes how to extend and change Nixpkgs using overlays.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/using/overlays.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#chap-overlays

# Overlays {#chap-overlays}

This chapter describes how to extend and change Nixpkgs using overlays.  Overlays are used to add layers in the fixed-point used by Nixpkgs to compose the set of all packages.

Nixpkgs can be configured with a list of overlays, which are applied in order. This means that the order of the overlays can be significant if multiple layers override the same package.

## Related cairns

- [[nix-reference]]
