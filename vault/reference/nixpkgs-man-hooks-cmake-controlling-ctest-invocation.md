---
source: cairns/nixpkgs-man-hooks-cmake-controlling-ctest-invocation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-cmake-controlling-ctest-invocation

> nixpkgs manual, hooks/cmake.section.md: Controlling CTest invocation -- By default tests are run by make in `checkPhase` or by ninja if `ninja` is available in `nativeBuildInputs`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/cmake.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#cmake-ctest

## Controlling CTest invocation {#cmake-ctest}

By default tests are run by make in [`checkPhase`](#ssec-check-phase) or by [ninja](#ninja) if `ninja` is
available in `nativeBuildInputs`. Makefile and Ninja generators produce the `test` target, which invokes `ctest` under the hood.
This makes passing additional arguments to `ctest` difficult, so it's possible to invoke it directly in `checkPhase`
by adding `ctestCheckHook` to `nativeCheckInputs`.

## Related cairns

- [[nix-reference]]
