---
source: cairns/determinate-man-protocols-wasm-float-operations.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-wasm-float-operations

> determinate 3.24.5-main.59ec5e4 manual, protocols/wasm.md: Float Operations -- `make_float(x: f64) -> ValueId` Creates a Nix float value.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/wasm.md`

### Float Operations

#### `make_float(x: f64) -> ValueId`

Creates a Nix float value.

**Parameters:**
- `x` - The float value

**Returns:** Value ID of the created float

#### `get_float(value: ValueId) -> f64`

Extracts a float from a Nix value. Throws an error if the value is not a float.

**Parameters:**
- `value` - ID of a Nix float value

**Returns:** The float value

## Related cairns

- [[nix-reference]]
