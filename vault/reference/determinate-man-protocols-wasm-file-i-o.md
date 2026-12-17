---
source: cairns/determinate-man-protocols-wasm-file-i-o.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-wasm-file-i-o

> determinate 3.24.5-main.59ec5e4 manual, protocols/wasm.md: File I/O -- `read_file_v2(path: ValueId) -> u64` Reads a file into a buffer in Wasm memory allocated by the host.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/wasm.md`

### File I/O

#### `read_file_v2(path: ValueId) -> u64`

Reads a file into a buffer in Wasm memory allocated by the host.

**Parameters:**
- `path` - Value ID of a Nix path value

**Returns:** The pointer to the buffer in the low 32 bits, and the file size in bytes in the high 32 bits.

**Note:** The buffer is allocated by calling `nix_wasm_alloc(n, 1)` (see [Guest Allocator](#guest-allocator)), and the module is responsible for freeing it.

## Related cairns

- [[nix-reference]]
