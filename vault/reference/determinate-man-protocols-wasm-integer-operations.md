---
source: cairns/determinate-man-protocols-wasm-integer-operations.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-wasm-integer-operations

> determinate 3.24.5-main.59ec5e4 manual, protocols/wasm.md: Integer Operations -- `make_int(n: i64) -> ValueId` Creates a Nix integer value.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/wasm.md`

### Integer Operations

#### `make_int(n: i64) -> ValueId`

Creates a Nix integer value.

**Parameters:**
- `n` - The integer value

**Returns:** Value ID of the created integer

#### `get_int(value: ValueId) -> i64`

Extracts an integer from a Nix value. Throws an error if the value is not an integer.

**Parameters:**
- `value` - ID of a Nix integer value

**Returns:** The integer value

## Related cairns

- [[nix-reference]]
