+++
name = "nix-lib-types-ints"
description = "lib.types.ints -- `types.ints.{s8, s16, s32}` : Signed integers with a fixed length (8, 16 or 32 bits)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-ints"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.ints

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:614` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

`types.ints.{s8, s16, s32}`

:   Signed integers with a fixed length (8, 16 or 32 bits). They go from
    −2^n/2 to
    2^n/2−1 respectively (e.g. `−128` to
    `127` for 8 bits).

`types.ints.unsigned`

:   An unsigned integer (that is >= 0).

`types.ints.{u8, u16, u32}`

:   Unsigned integers with a fixed length (8, 16 or 32 bits). They go
    from 0 to 2^n−1 respectively (e.g. `0`
    to `255` for 8 bits).

`types.ints.between` *`lowest highest`*

:   An integer between *`lowest`* and *`highest`* (both inclusive).

    :::{.example}
    # `lib.types.ints.between` usage example

    ```nix
    (ints.between 0 100).check (-1)
    => false
    (ints.between 0 100).check (101)
    => false
    (ints.between 0 0).check 0
    => true
    ```

    :::

`types.ints.positive`

:   A positive integer (that is > 0).
