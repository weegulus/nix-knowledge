---
source: cairns/nixpkgs-man-hooks-aws-c-common.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-aws-c-common

> nixpkgs manual, hooks/aws-c-common.section.md: `aws-c-common` -- This hook exposes its own CMake modules by setting `CMAKE_MODULE_PATH` through the `cmakeFlags` variable to the nonstandard `$out/lib/cmake` directory, as a...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/aws-c-common.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#aws-c-common

# `aws-c-common` {#aws-c-common}

This hook exposes its own [CMake](#cmake) modules by setting [`CMAKE_MODULE_PATH`](https://cmake.org/cmake/help/latest/variable/CMAKE_MODULE_PATH.html) through [the `cmakeFlags` variable](#cmake-flags)
to the nonstandard `$out/lib/cmake` directory, as a workaround for [an upstream bug](https://github.com/awslabs/aws-c-common/issues/844).

## Related cairns

- [[nix-reference]]
