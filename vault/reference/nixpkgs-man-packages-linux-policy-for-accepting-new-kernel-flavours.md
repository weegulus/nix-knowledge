---
source: cairns/nixpkgs-man-packages-linux-policy-for-accepting-new-kernel-flavours.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-linux-policy-for-accepting-new-kernel-flavours

> nixpkgs manual, packages/linux.section.md: Policy for accepting new kernel flavours -- No new downstream kernels are accepted into nixpkgs.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/linux.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-linux-new-kernels

### Policy for accepting new kernel flavours {#sec-linux-new-kernels}

No new downstream kernels are accepted into nixpkgs. That includes kernels that use the mainline
sourcetree, but a different configuration. Kernels for extended hardware support should go
to [nixos-hardware](github.com/NixOS/nixos-hardware) instead.

## Related cairns

- [[nix-reference]]
