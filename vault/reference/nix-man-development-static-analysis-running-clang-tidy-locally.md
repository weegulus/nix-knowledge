---
source: cairns/nix-man-development-static-analysis-running-clang-tidy-locally.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-static-analysis-running-clang-tidy-locally

> nix 2.35.6+jobserver (live) manual, development/static-analysis.md: Running clang-tidy locally -- To run clang-tidy on the entire codebase in the development shell:

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/static-analysis.md`
url: https://nix.dev/manual/nix/latest/development/static-analysis.html

## Running clang-tidy locally

To run clang-tidy on the entire codebase in the development shell:

```console
$ nix develop .#native-clangStdenv
$ configurePhase
$ meson compile -C build clang-tidy
```

This will analyze all C++ source files and report any warnings.

To automatically apply fixes for certain warnings:

```console
$ meson compile -C build clang-tidy-fix
```

> **Warning**
>
> Review the changes before committing, as automatic fixes may not always be correct.

## Related cairns

- [[nix-reference]]
