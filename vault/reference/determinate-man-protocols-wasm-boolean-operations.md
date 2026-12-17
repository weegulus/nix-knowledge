---
source: cairns/determinate-man-protocols-wasm-boolean-operations.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-wasm-boolean-operations

> determinate 3.24.5-main.59ec5e4 manual, protocols/wasm.md: Boolean Operations -- `make_bool(b: i32) -> ValueId` Creates a Nix Boolean value.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/wasm.md`

### Boolean Operations

#### `make_bool(b: i32) -> ValueId`

Creates a Nix Boolean value.

**Parameters:**
- `b` - Boolean value (0 = false, non-zero = true)

**Returns:** Value ID of the created Boolean

#### `get_bool(value: ValueId) -> i32`

Extracts a Boolean from a Nix value. Throws an error if the value is not a Boolean.

**Parameters:**
- `value` - ID of a Nix Boolean value

**Returns:** 0 for false, 1 for true

## Related cairns

- [[nix-reference]]
