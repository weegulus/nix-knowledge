---
source: cairns/determinate-man-protocols-wasm-string-operations.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-wasm-string-operations

> determinate 3.24.5-main.59ec5e4 manual, protocols/wasm.md: String Operations -- `make_string(ptr: u32, len: u32) -> ValueId` Creates a Nix string value from Wasm memory.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/wasm.md`

### String Operations

#### `make_string(ptr: u32, len: u32) -> ValueId`

Creates a Nix string value from Wasm memory.

**Parameters:**
- `ptr` - Pointer to a string in Wasm memory
- `len` - Length of the string in bytes

**Note:** Strings do not require a null terminator.

**Returns:** Value ID of the created string

#### `copy_string(value: ValueId, ptr: u32, max_len: u32) -> u32`

Copies a Nix string value into Wasm memory.

**Parameters:**
- `value` - ID of a string value
- `ptr` - Pointer to buffer in Wasm memory
- `max_len` - Maximum number of bytes to copy

**Returns:** The actual length of the string in bytes

**Note:** If the returned length is greater than `max_len`, no data is copied. Call again with a larger buffer to get the full string.

## Related cairns

- [[nix-reference]]
