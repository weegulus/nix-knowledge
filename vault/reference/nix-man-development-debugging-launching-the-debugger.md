---
source: cairns/nix-man-development-debugging-launching-the-debugger.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-debugging-launching-the-debugger

> nix 2.35.6+jobserver (live) manual, development/debugging.md: Launching the Debugger -- To debug the Nix binary, run:

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/debugging.md`
url: https://nix.dev/manual/nix/latest/development/debugging.html

### Launching the Debugger

To debug the Nix binary, run:

```console
[nix-shell]$ gdb --args ../outputs/out/bin/nix
```

On macOS, use `lldb`:

```console
[nix-shell]$ lldb -- ../outputs/out/bin/nix
```

## Related cairns

- [[nix-reference]]
