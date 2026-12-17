---
source: cairns/nix-man-store-file-system-object.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-file-system-object

> nix 2.35.6+jobserver (live) manual, store/file-system-object.md: File System Object -- Nix uses a simplified model of the file system, which consists of file system objects.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/file-system-object.md`
url: https://nix.dev/manual/nix/latest/store/file-system-object.html

# File System Object

Nix uses a simplified model of the file system, which consists of file system objects.
Every file system object is one of the following:

 - [**Regular File**]{#regular}

   - A possibly empty sequence of bytes for contents
   - A single boolean representing the [executable](https://en.m.wikipedia.org/wiki/File-system_permissions#Permissions) permission

 - [**Directory**]{#directory}

   Mapping of names to child file system objects

 - [**Symbolic link**]{#symlink}

   An arbitrary string, known as the *target* of the symlink.

   In general, Nix does not assign any semantics to symbolic links.
   Certain operations however, may make additional assumptions and attempt to use the target to find another file system object.

   > See [the Wikipedia article on symbolic links](https://en.m.wikipedia.org/wiki/Symbolic_link) for background information if you are unfamiliar with this Unix concept.

File system objects and their children form a tree.
A bare file or symlink can be a root file system object.

Nix does not encode any other file system notions such as [hard links](https://en.m.wikipedia.org/wiki/Hard_link), [permissions](https://en.m.wikipedia.org/wiki/File-system_permissions), timestamps, or other metadata.

## Related cairns

- [[nix-reference]]
