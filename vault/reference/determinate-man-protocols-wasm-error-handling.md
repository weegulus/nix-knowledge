---
source: cairns/determinate-man-protocols-wasm-error-handling.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-wasm-error-handling

> determinate 3.24.5-main.59ec5e4 manual, protocols/wasm.md: Error Handling -- `panic(ptr: u32, len: u32)` Aborts execution with an error message.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/wasm.md`

### Error Handling

#### `panic(ptr: u32, len: u32)`

Aborts execution with an error message.

**Parameters:**
- `ptr` - Pointer to UTF-8 encoded error message in Wasm memory
- `len` - Length of the error message in bytes

#### `warn(ptr: u32, len: u32)`

Emits a warning message.

**Parameters:**
- `ptr` - Pointer to UTF-8 encoded warning message in Wasm memory
- `len` - Length of the warning message in bytes

## Related cairns

- [[nix-reference]]
