+++
name = "nixpkgs-man-hooks-cmake-ctest-variables"
description = "nixpkgs manual, hooks/cmake.section.md: CTest Variables -- `disabledTests` Allows to disable running a list of tests."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/cmake.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#cmake-ctest-variables

### CTest Variables {#cmake-ctest-variables}

#### `disabledTests` {#cmake-ctest-disabled-tests}

Allows to disable running a list of tests. Note that regular expressions are not supported by `disabledTests`, but
it can be combined with `--exclude-regex` option.

#### `ctestFlags` {#cmake-ctest-flags}

Additional options passed to `ctest` together with `checkFlags`.
