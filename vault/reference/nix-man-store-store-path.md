---
source: cairns/nix-man-store-store-path.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-store-path

> nix 2.35.6+jobserver (live) manual, store/store-path.md: Store Path and Store Directory -- Nix's [store object] and [file system object] data models are minimal and abstract.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/store-path.md`
url: https://nix.dev/manual/nix/latest/store/store-path.html

# Store Path and Store Directory

Nix's [store object] and [file system object] data models are minimal and abstract.
But to actually be used by software, store objects need to be made available through the operating system's file system.

This is done by exposing all the store objects in a single *[store directory][store directory path]*.
Every entry in that directory is a *[store path base name]* pointing to a store object.
Store objects exposed in this way can then be referenced by *[store paths][store path]*.

[store object]: ./store-object.md
[file system object]: ./file-system-object.md
[store path]: #store-path
[store path base name]: #base-name
[store directory path]: #store-directory-path

## Related cairns

- [[nix-reference]]
