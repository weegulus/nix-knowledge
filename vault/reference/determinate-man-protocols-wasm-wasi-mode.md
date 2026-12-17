---
source: cairns/determinate-man-protocols-wasm-wasi-mode.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-wasm-wasi-mode

> determinate 3.24.5-main.59ec5e4 manual, protocols/wasm.md: WASI Mode -- WASI mode is automatically used when the module imports a `wasi_snapshot_preview1` function.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/wasm.md`

### WASI Mode

WASI mode is automatically used when the module imports a `wasi_snapshot_preview1` function.

Usage:
```nix
builtins.wasm {
  path = <module>;
} <arg>
```

Every WASI module must export:
- A `memory` object that the host can use to read/write data.
- `_start()`, the standard WASI entry point. This function takes no parameters.

The input value is passed as a command-line argument: `argv[1]` is set to the decimal representation of the `ValueId` of the input value.

To return a result to Nix, the module must call the `return_to_nix` host function (see below) with the `ValueId` of the result. If `_start` finishes without calling `return_to_nix`, an error is raised.

Standard output and standard error from the WASI module are captured and emitted as Nix warnings (one warning per line).

## Related cairns

- [[nix-reference]]
