---
source: cairns/nixos-man-administration-system-state.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-administration-system-state

> NixOS manual, administration/system-state.chapter.md: Necessary system state -- Normally — on systems with a persistent `rootfs` — system services can persist state to the filesystem without administrator intervention.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/administration/system-state.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#ch-system-state

# Necessary system state {#ch-system-state}

Normally — on systems with a persistent `rootfs` — system services can persist state to
the filesystem without administrator intervention.

However, it is possible and not-uncommon to create [impermanent systems], whose
`rootfs` is either a `tmpfs` or reset during boot. While NixOS itself supports
this kind of configuration, special care needs to be taken.

[impermanent systems]: https://wiki.nixos.org/wiki/Impermanence

## Related cairns

- [[nix-reference]]
