---
source: cairns/determinate-man-protocols-wasm-guest-allocator.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-wasm-guest-allocator

> determinate 3.24.5-main.59ec5e4 manual, protocols/wasm.md: Guest Allocator -- Some host functions return data in a buffer that the host allocates inside the Wasm memory.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/wasm.md`

### Guest Allocator

Some host functions return data in a buffer that the host allocates inside the Wasm memory. Modules (WASI or non-WASI) that call these functions must export:

- `nix_wasm_alloc(size: u32, align: u32) -> u32`, a function that allocates `size` bytes with alignment `align` (a power of two) and returns a pointer to them.

The module owns the returned buffer and is responsible for freeing it.

## Related cairns

- [[nix-reference]]
