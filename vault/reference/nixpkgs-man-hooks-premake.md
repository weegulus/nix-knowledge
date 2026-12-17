---
source: cairns/nixpkgs-man-hooks-premake.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-premake

> nixpkgs manual, hooks/premake.section.md: Premake -- This setup hook attempts to configure the package using the Premake build configuration system.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/premake.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#premake-hook

# Premake {#premake-hook}

This setup hook attempts to configure the package using [the Premake build configuration system](https://premake.github.io/). It overrides the `configurePhase` by default, if none exists.

[]{#premake-hook-premakefile} The Premakefile to use can be specified by setting `premakefile` in the derivation.

[]{#premake-hook-premakeFlagsArray} The flags passed to Premake can be configured by adding strings to the `premakeFlags` list.

## Related cairns

- [[nix-reference]]
