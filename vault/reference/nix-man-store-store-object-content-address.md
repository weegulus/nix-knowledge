---
source: cairns/nix-man-store-store-object-content-address.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-store-object-content-address

> nix 2.35.6+jobserver (live) manual, store/store-object/content-address.md: Content-Addressing Store Objects -- Just [like][fso-ca] [File System Objects][File System Object], [Store Objects][Store Object] can also be content-addressed, unless they are input-addressed.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/store-object/content-address.md`
url: https://nix.dev/manual/nix/latest/store/store-object/content-address.html

# Content-Addressing Store Objects

Just [like][fso-ca] [File System Objects][File System Object],
[Store Objects][Store Object] can also be [content-addressed](https://nix.dev/manual/nix/latest/glossary.html#gloss-content-address),
unless they are [input-addressed](https://nix.dev/manual/nix/latest/glossary.html#gloss-input-addressed-store-object).

For store objects, the content address we produce will take the form of a [Store Path] rather than regular hash.
In particular, the content-addressing scheme will ensure that the digest of the store path is solely computed from the

- file system object graph (the root one and its children, if it has any)
- references
- [store directory path](../store-path.md#store-directory-path)
- name

of the store object, and not any other information, which would not be an intrinsic property of that store object.

For the full specification of the algorithms involved, see the [specification of store path digests][sp-spec].

[File System Object]: ../file-system-object.md
[Store Object]: ../store-object.md
[Store Path]: ../store-path.md

## Related cairns

- [[nix-reference]]
