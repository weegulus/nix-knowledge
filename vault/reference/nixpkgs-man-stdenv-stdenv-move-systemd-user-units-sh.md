---
source: cairns/nixpkgs-man-stdenv-stdenv-move-systemd-user-units-sh.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-stdenv-stdenv-move-systemd-user-units-sh

> nixpkgs manual, stdenv/stdenv.chapter.md: `move-systemd-user-units.sh` -- This setup hook moves any systemd user units installed in the `lib/` subdirectory into `share/`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/stdenv.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#move-systemd-user-units.sh

### `move-systemd-user-units.sh` {#move-systemd-user-units.sh}

This setup hook moves any systemd user units installed in the `lib/` subdirectory into `share/`. In addition, a link is provided from `share/` to `lib/` for compatibility. This is needed for systemd to find user services when installed into the user profile.

This hook only runs when compiling for Linux.

## Related cairns

- [[nix-reference]]
