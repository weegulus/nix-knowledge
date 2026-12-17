---
source: cairns/determinate-man-protocols-wasm-path-operations.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-wasm-path-operations

> determinate 3.24.5-main.59ec5e4 manual, protocols/wasm.md: Path Operations -- `make_path(base: ValueId, ptr: u32, len: u32) -> ValueId` Creates a Nix path value relative to a base path.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/wasm.md`

### Path Operations

#### `make_path(base: ValueId, ptr: u32, len: u32) -> ValueId`

Creates a Nix path value relative to a base path.

**Parameters:**
- `base` - ID of a path value
- `ptr` - Pointer to a string in Wasm memory
- `len` - Length of the path string in bytes

**Returns:** ID of a new path value

**Note:** The path string is interpreted relative to the base path. The resulting path is in the same source tree ("source accessor") as the original path.

#### `copy_path(value: ValueId, ptr: u32, max_len: u32) -> u32`

Copies a Nix path value into Wasm memory as an absolute path string.

**Parameters:**
- `value` - ID of a path value
- `ptr` - Pointer to buffer in Wasm memory
- `max_len` - Maximum number of bytes to copy

**Returns:** The actual length of the path string in bytes

**Note:** If the returned length is greater than `max_len`, no data is copied.

## Related cairns

- [[nix-reference]]
