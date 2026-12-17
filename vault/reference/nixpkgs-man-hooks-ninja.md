---
source: cairns/nixpkgs-man-hooks-ninja.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-ninja

> nixpkgs manual, hooks/ninja.section.md: ninja -- Overrides the build, install, and check phase to run ninja instead of make.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/ninja.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ninja

# ninja {#ninja}

Overrides the build, install, and check phase to run ninja instead of make. You can disable this behavior with `dontUseNinjaBuild`, `dontUseNinjaInstall`, and `dontUseNinjaCheck`, respectively. Parallel building is enabled by default in Ninja.

Note that if the [Meson setup hook](#meson) is also active, Ninja's install and check phases will be disabled in favor of Meson's.

## Related cairns

- [[nix-reference]]
