---
source: cairns/determinate-man-protocols-wasm-returning-results-wasi-mode-only.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-wasm-returning-results-wasi-mode-only

> determinate 3.24.5-main.59ec5e4 manual, protocols/wasm.md: Returning Results (WASI mode only) -- `return_to_nix(value: ValueId)` Returns a result value to the Nix evaluator from a WASI module.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/wasm.md`

### Returning Results (WASI mode only)

#### `return_to_nix(value: ValueId)`

Returns a result value to the Nix evaluator from a WASI module. This function is only available in WASI mode.

**Parameters:**
- `value` - ID of the Nix value to return as the result of the `builtins.wasm` call

**Note:** Calling this function immediately terminates the WASI module's execution. The module must call `return_to_nix` before finishing; otherwise, an error is raised.

## Related cairns

- [[nix-reference]]
