---
source: cairns/determinate-man-protocols-wasm-type-inspection.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-wasm-type-inspection

> determinate 3.24.5-main.59ec5e4 manual, protocols/wasm.md: Type Inspection -- `get_type(value: ValueId) -> u32` Returns the type of a Nix value.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/wasm.md`

### Type Inspection

#### `get_type(value: ValueId) -> u32`

Returns the type of a Nix value.

**Parameters:**
- `value` - ID of a Nix value

**Return values:**
- `1` - Integer
- `2` - Float
- `3` - Boolean
- `4` - String
- `5` - Path
- `6` - Null
- `7` - Attribute set
- `8` - List
- `9` - Function

**Note:** Forces evaluation of the value.

## Related cairns

- [[nix-reference]]
