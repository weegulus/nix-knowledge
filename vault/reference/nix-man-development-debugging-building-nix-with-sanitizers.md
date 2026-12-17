---
source: cairns/nix-man-development-debugging-building-nix-with-sanitizers.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-debugging-building-nix-with-sanitizers

> nix 2.35.6+jobserver (live) manual, development/debugging.md: Building Nix with sanitizers -- Nix can be built with Address and UB sanitizers using LLVM or GCC.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/debugging.md`
url: https://nix.dev/manual/nix/latest/development/debugging.html

## Building Nix with sanitizers

Nix can be built with [Address](https://clang.llvm.org/docs/AddressSanitizer.html) and
[UB](https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html) sanitizers using LLVM
or GCC. This is useful when debugging memory corruption issues.

```console
[nix-shell]$ export mesonBuildType=debugoptimized
[nix-shell]$ appendToVar mesonFlags "-Dlibexpr:gc=disabled" # Disable Boehm
[nix-shell]$ appendToVar mesonFlags "-Db_sanitize=address,undefined"
```

## Related cairns

- [[nix-reference]]
