---
source: cairns/nixpkgs-man-hooks-meson.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-meson

> nixpkgs manual, hooks/meson.section.md: Meson -- Meson is an open source meta build system meant to be fast and user-friendly.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/meson.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#meson

# Meson {#meson}

[Meson](https://mesonbuild.com/) is an open source meta build system meant to be
fast and user-friendly.

In Nixpkgs, meson comes with a setup hook that overrides the configure, check,
and install phases.

Being a meta build system, meson needs an accompanying backend. In the context
of Nixpkgs, the typical companion backend is [Ninja](#ninja), that provides a
setup hook registering ninja-based build and install phases.

## Related cairns

- [[nix-reference]]
