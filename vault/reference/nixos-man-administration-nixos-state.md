---
source: cairns/nixos-man-administration-nixos-state.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-administration-nixos-state

> NixOS manual, administration/nixos-state.section.md: `/nix` -- NixOS needs the entirety of `/nix` to be persistent, as it includes: - `/nix/store`, which contains all the system's executables, libraries, and supporting d...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/administration/nixos-state.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-state-nix

## `/nix` {#sec-state-nix}

NixOS needs the entirety of `/nix` to be persistent, as it includes:
- `/nix/store`, which contains all the system's executables, libraries, and supporting data;
- `/nix/var/nix`, which contains:
  - the Nix daemon's database;
  - roots whose transitive closure is preserved when garbage-collecting the Nix store;
  - system-wide and per-user profiles.

## Related cairns

- [[nix-reference]]
