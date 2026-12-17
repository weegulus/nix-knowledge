---
source: cairns/nix-man-store-file-system-object-os-file-system.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-file-system-object-os-file-system

> nix 2.35.6+jobserver (live) manual, store/file-system-object/os-file-system.md: Exposing File System Objects in real operating system file systems -- Nix's [file system object] data model is minimal.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/file-system-object/os-file-system.md`
url: https://nix.dev/manual/nix/latest/store/file-system-object/os-file-system.html

# Exposing File System Objects in real operating system file systems

Nix's [file system object] data model is minimal.
All the various other bits and pieces of real world filesystem interfaces, such as [extended file attributes](https://en.wikipedia.org/wiki/Extended_file_attributes), are specifically ignored to reduce our interface surface and the reproducibility issues associated with a larger interface.
In the view of Nix's developers, the types of simple, fine-grained batch jobs (typically, building software) that Nix specializes in simply don't benefit enough from that extra complexity for it to be worth the costs of supporting it.

But to actually be used by software, file system objects need to be made available through the operating system's file system.
This is sometimes called "mounting" or "exposing" the file system object, though do note it may or may not be implemented with what the operating system calls "mounting".

[file system object]: ../file-system-object.md

## Related cairns

- [[nix-reference]]
