+++
name = "nix-man-development-debugging-building-nix-with-debug-symbols"
description = "nix 2.35.6+jobserver (live) manual, development/debugging.md: Building Nix with Debug Symbols -- In the development shell, `mesonBuildType` is set automatically to `debugoptimized`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/debugging.md`
url: https://nix.dev/manual/nix/latest/development/debugging.html

## Building Nix with Debug Symbols

In the development shell, `mesonBuildType` is set automatically to `debugoptimized`. This builds Nix with debug symbols, which are essential for effective debugging.

It is also possible to build without optimization for faster build:

```console
[nix-shell]$ NIX_HARDENING_ENABLE=$(printLines $NIX_HARDENING_ENABLE | grep -v fortify)
[nix-shell]$ export mesonBuildType=debug
```

(The first line is needed because `fortify` hardening requires at least some optimization.)
