---
source: cairns/nix-man-development-debugging-using-the-debugger.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-debugging-using-the-debugger

> nix 2.35.6+jobserver (live) manual, development/debugging.md: Using the Debugger -- Inside the debugger, you can set breakpoints, run the program, and inspect variables.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/debugging.md`
url: https://nix.dev/manual/nix/latest/development/debugging.html

### Using the Debugger

Inside the debugger, you can set breakpoints, run the program, and inspect variables.

```gdb
(gdb) break main
(gdb) run <arguments>
```

Refer to the [GDB Documentation](https://www.gnu.org/software/gdb/documentation/) for comprehensive usage instructions.

On macOS, use `lldb`:

```lldb
(lldb) breakpoint set --name main
(lldb) process launch -- <arguments>
```

Refer to the [LLDB Tutorial](https://lldb.llvm.org/use/tutorial.html) for comprehensive usage instructions.

## Related cairns

- [[nix-reference]]
