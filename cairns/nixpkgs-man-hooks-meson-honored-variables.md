+++
name = "nixpkgs-man-hooks-meson-honored-variables"
description = "nixpkgs manual, hooks/meson.section.md: Honored variables -- The following variables commonly used by `stdenv.mkDerivation` are honored by Meson setup hook."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/meson.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#meson-honored-variables

### Honored variables {#meson-honored-variables}

The following variables commonly used by `stdenv.mkDerivation` are honored by
Meson setup hook.

- `prefixKey`
- `enableParallelBuilding`
- `enableParallelChecking`
- `disabledTests`

#### `disabledTests` {#meson-disabled-tests}

Specifies a list of tests to skip in `mesonCheckPhase`.
You can optionally specify a subproject using a colon prefix, e.g. `subproject:test_name`.
Meson will pick up the main project name as a default if no subproject is specified.
