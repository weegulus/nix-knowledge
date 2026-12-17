---
source: cairns/determinate-man-protocols-wasm-list-operations.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-wasm-list-operations

> determinate 3.24.5-main.59ec5e4 manual, protocols/wasm.md: List Operations -- `make_list(ptr: u32, len: u32) -> ValueId` Creates a Nix list from an array of value IDs in Wasm memory.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/wasm.md`

### List Operations

#### `make_list(ptr: u32, len: u32) -> ValueId`

Creates a Nix list from an array of value IDs in Wasm memory.

**Parameters:**
- `ptr` - Pointer to array of `ValueId` (u32) in Wasm memory
- `len` - Number of elements in the array

**Returns:** Value ID of the created list

**Note:** The array must contain `len * 4` bytes (each ValueId is 4 bytes).

#### `copy_list(value: ValueId, ptr: u32, max_len: u32) -> u32`

Copies a Nix list into Wasm memory as an array of value IDs.

**Parameters:**
- `value` - ID of a list value
- `ptr` - Pointer to buffer in Wasm memory
- `max_len` - Maximum number of elements to copy

**Returns:** The actual number of elements in the list

**Note:** If the returned length is greater than `max_len`, no data is copied. Each element is written as a `ValueId` (4 bytes). The buffer must be `max_len * 4` bytes large.

## Related cairns

- [[nix-reference]]
