---
source: cairns/nixpkgs-man-hooks-cmake-cmake-exclusive-variables.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-cmake-cmake-exclusive-variables

> nixpkgs manual, hooks/cmake.section.md: CMake Exclusive Variables -- `cmakeFlags` Controls the flags passed to `cmake setup` during configure phase.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/cmake.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#cmake-exclusive-variables

### CMake Exclusive Variables {#cmake-exclusive-variables}

#### `cmakeFlags` {#cmake-flags}

Controls the flags passed to `cmake setup` during configure phase.

#### `cmakeBuildDir` {#cmake-build-dir}

Directory where CMake will put intermediate files.

Setting this can be useful for debugging multiple CMake builds while in the same source directory, for example, when building for different platforms.
Different values for each build will prevent build artifacts from interfering with each other.
This setting has no tangible effect when running the build in a sandboxed derivation.

The default value is `build`.

#### `cmakeBuildType` {#cmake-build-type}

Build type of cmake output.

Internally populates the `CMAKE_BUILD_TYPE` cmake flag.

The default value is `Release`.

#### `dontUseCmakeConfigure` {#dont-use-cmake-configure}

When set to true, don't use the predefined `cmakeConfigurePhase`.

## Related cairns

- [[nix-reference]]
