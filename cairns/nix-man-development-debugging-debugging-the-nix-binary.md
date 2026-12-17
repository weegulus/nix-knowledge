+++
name = "nix-man-development-debugging-debugging-the-nix-binary"
description = "nix 2.35.6+jobserver (live) manual, development/debugging.md: Debugging the Nix Binary -- Obtain your preferred debugger within the development shell:"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/debugging.md`
url: https://nix.dev/manual/nix/latest/development/debugging.html

## Debugging the Nix Binary

Obtain your preferred debugger within the development shell:

```console
[nix-shell]$ nix-shell -p gdb
```

On macOS, use `lldb`:

```console
[nix-shell]$ nix-shell -p lldb
```
