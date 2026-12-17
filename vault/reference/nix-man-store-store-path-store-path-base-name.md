---
source: cairns/nix-man-store-store-path-store-path-base-name.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-store-path-store-path-base-name

> nix 2.35.6+jobserver (live) manual, store/store-path.md: Store Path Base Name -- Nix implements references to store objects as *store path base names*.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/store-path.md`
url: https://nix.dev/manual/nix/latest/store/store-path.html#base-name

## Store Path Base Name {#base-name}

Nix implements references to store objects as *store path base names*.

Think of a store path base name as an [opaque], [unique identifier]:
The only way to obtain a store path base name is by adding or building store objects.
A store path base name will always reference exactly one store object.

[opaque]: https://en.m.wikipedia.org/wiki/Opaque_data_type
[unique identifier]: https://en.m.wikipedia.org/wiki/Unique_identifier

Store path base names are pairs of

- A 20-byte [digest]{#digest} for identification
- A symbolic [name]{#name} for people to read

> **Example**
>
> - Digest: `q06x3jll2yfzckz2bzqak089p43ixkkq`
> - Name:   `firefox-33.1`

A store path base name is rendered to a string as the concatenation of

- Digest rendered in [Nix32], a variant of [Base32] (20 hash bytes become 32 ASCII characters)
- Hyphen (`-`)
- Name

> **Example**
>
> ```
> q06x3jll2yfzckz2bzqak089p43ixkkq-firefox-33.1
> |------------------------------| |----------|
>               digest                 name
> ```

[Nix32]: https://nix.dev/manual/nix/latest/protocols/nix32.html
[Base32]: https://en.wikipedia.org/wiki/Base32

Exactly how the digest is calculated depends on the type of store object being referenced.
Store path digests are *supposed* to be opaque, and so for most operations, it is not necessary to know the details.
That said, the manual has a full [specification of store path digests](https://nix.dev/manual/nix/latest/protocols/store-path.html).

## Related cairns

- [[nix-reference]]
