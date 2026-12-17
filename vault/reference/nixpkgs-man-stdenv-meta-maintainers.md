---
source: cairns/nixpkgs-man-stdenv-meta-maintainers.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-stdenv-meta-maintainers

> nixpkgs manual, stdenv/meta.chapter.md: `maintainers` -- A list of the maintainers of this Nix expression.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/meta.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#var-meta-maintainers

### `maintainers` {#var-meta-maintainers}

A list of the maintainers of this Nix expression. Maintainers are defined in [`nixpkgs/maintainers/maintainer-list.nix`](https://github.com/NixOS/nixpkgs/blob/master/maintainers/maintainer-list.nix). There is no restriction to becoming a maintainer, just add yourself to that list in a separate commit titled “maintainers: add alice” in the same pull request, and reference maintainers with `maintainers = with lib.maintainers; [ alice bob ]`.

## Related cairns

- [[nix-reference]]
