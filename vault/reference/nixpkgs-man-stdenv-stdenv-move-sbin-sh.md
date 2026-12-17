---
source: cairns/nixpkgs-man-stdenv-stdenv-move-sbin-sh.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-stdenv-stdenv-move-sbin-sh

> nixpkgs manual, stdenv/stdenv.chapter.md: `move-sbin.sh` -- This setup hook moves any binaries installed in the `sbin/` subdirectory into `bin/`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/stdenv.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#move-sbin.sh

### `move-sbin.sh` {#move-sbin.sh}

This setup hook moves any binaries installed in the `sbin/` subdirectory into `bin/`. In addition, a link is provided from `sbin/` to `bin/` for compatibility.

## Related cairns

- [[nix-reference]]
