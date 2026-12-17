---
source: cairns/determinate-man-protocols-wasm-attribute-set-operations.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-wasm-attribute-set-operations

> determinate 3.24.5-main.59ec5e4 manual, protocols/wasm.md: Attribute Set Operations -- `make_attrset(ptr: u32, len: u32) -> ValueId` Creates a Nix attribute set from an array of attributes in Wasm memory.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/wasm.md`

### Attribute Set Operations

#### `make_attrset(ptr: u32, len: u32) -> ValueId`

Creates a Nix attribute set from an array of attributes in Wasm memory.

**Parameters:**
- `ptr` - Pointer to array of attribute structures in Wasm memory
- `len` - Number of attributes

**Returns:** Value ID of the created attribute set

**Attribute structure format:**
```c
struct Attr {
    name_ptr: u32,   // Pointer to attribute name
    name_len: u32,   // Length of attribute name in bytes
    value_id: u32,   // ID of the attribute value
}
```

Each `Attr` element is 12 bytes (3 × 4 bytes).

#### `get_attrset(value: ValueId, ptr: u32, len: u32) -> u64`

Copies the attribute names and value IDs of a Nix attribute set into Wasm memory in a single call.

**Parameters:**
- `value` - ID of a Nix attribute set value
- `ptr` - Pointer to buffer in Wasm memory
- `len` - Size of the buffer in bytes

**Returns:** The pointer to the buffer that was written in the low 32 bits, and the number of bytes written in the high 32 bits.

**Note:** If the data fits in the `len` bytes at `ptr`, that buffer is used and `ptr` is returned. Otherwise, the host allocates a buffer of exactly the required size by calling `nix_wasm_alloc(size, 4)` (see [Guest Allocator](#guest-allocator)), and returns a pointer to that buffer instead. The module is responsible for freeing it. It is an error if the buffer is too small and the module does not export `nix_wasm_alloc`.

**Output format:**

- A `u32` specifying the number of attributes `n`.
- `n` `ValueId`s (4 bytes each) of the attribute values, in lexicographically sorted order of the attribute names.
- The `n` attribute names in the same order, each terminated by a null byte.

The buffer is aligned to 4 bytes, so `ptr` must be a multiple of 4.

#### `copy_attrset(value: ValueId, ptr: u32, max_len: u32) -> u32`

> **Warning**
>
> This function is deprecated. Use `get_attrset` instead.

Copies a Nix attribute set into Wasm memory as an array of attribute structures.

**Parameters:**
- `value` - ID of a Nix attribute set value
- `ptr` - Pointer to buffer in Wasm memory
- `max_len` - Maximum number of attributes to copy

**Returns:** The actual number of attributes in the set

**Note:** If the returned length is greater than `max_len`, no data is copied.

**Output structure format:**
```c
struct Attr {
    value_id: u32,   // ID of the attribute value
    name_len: u32,   // Length of attribute name in bytes
}
```

Each attribute is 8 bytes (2 × 4 bytes). Use `copy_attrname` to retrieve attribute names.

#### `copy_attrname(value: ValueId, attr_idx: u32, ptr: u32, len: u32)`

> **Warning**
>
> This function is deprecated. Use `get_attrset` instead.

Copies an attribute name into Wasm memory.

**Parameters:**
- `value` - ID of a Nix attribute set value
- `attr_idx` - Index of the attribute (from `copy_attrset`)
- `ptr` - Pointer to buffer in Wasm memory
- `len` - Length of the buffer (must exactly match the attribute name length)

**Note:** Throws an error if `len` doesn't match the attribute name length or if `attr_idx` is out of bounds.

#### `get_attr(value: ValueId, ptr: u32, len: u32) -> ValueId`

Gets an attribute value from an attribute set by name.

**Parameters:**
- `value` - ID of a Nix attribute set value
- `ptr` - Pointer to the attribute name in Wasm memory
- `len` - Length of the attribute name in bytes

**Returns:** Value ID of the attribute value, or 0 if the attribute doesn't exist

## Related cairns

- [[nix-reference]]
