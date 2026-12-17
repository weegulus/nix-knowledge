---
source: cairns/nixpkgs-man-stdenv-stdenv-writable-tmpdir-as-home-sh.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-stdenv-stdenv-writable-tmpdir-as-home-sh

> nixpkgs manual, stdenv/stdenv.chapter.md: `writable-tmpdir-as-home.sh` -- This setup hook ensures that the directory specified by the `HOME` environment variable is writable.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/stdenv.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#writable-tmpdir-as-home.sh

### `writable-tmpdir-as-home.sh` {#writable-tmpdir-as-home.sh}

This setup hook ensures that the directory specified by the `HOME` environment
variable is writable. If it is not, the hook assigns `HOME` to a writable
directory (in `.home` in `$NIX_BUILD_TOP`). This adjustment is necessary for
certain packages that require write access to a home directory.

By setting `HOME` to a writable directory, this setup hook prevents failures in
packages that attempt to write to the home directory.

## Related cairns

- [[nix-reference]]
