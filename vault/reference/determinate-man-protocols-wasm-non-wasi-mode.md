---
source: cairns/determinate-man-protocols-wasm-non-wasi-mode.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-wasm-non-wasi-mode

> determinate 3.24.5-main.59ec5e4 manual, protocols/wasm.md: Non-WASI Mode -- Non-WASI mode is used when the module does not import from `wasi_snapshot_preview1`.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/wasm.md`

### Non-WASI Mode

Non-WASI mode is used when the module does **not** import from `wasi_snapshot_preview1`.

Usage:
```nix
builtins.wasm {
  path = <module>;
  function = <function-name>;
} <arg>
```

Every Wasm module used in non-WASI mode must export:
- A `memory` object that the host can use to read/write data.
- `nix_wasm_init_v1()`, a function that is called once when the module is instantiated.
- The entry point function, whose name is specified by the `function` attribute. It takes a single `ValueId` and returns a single `ValueId` (i.e. it has type `fn(arg: u32) -> u32`).

## Related cairns

- [[nix-reference]]
