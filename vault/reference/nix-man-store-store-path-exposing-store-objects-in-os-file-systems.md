---
source: cairns/nix-man-store-store-path-exposing-store-objects-in-os-file-systems.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-store-path-exposing-store-objects-in-os-file-systems

> nix 2.35.6+jobserver (live) manual, store/store-path.md: Exposing Store Objects in OS File Systems -- Not every store can be accessed through the file system.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/store-path.md`
url: https://nix.dev/manual/nix/latest/store/store-path.html#exposing

## Exposing Store Objects in OS File Systems {#exposing}

Not every store can be accessed through the file system.
But if the store has a file system representation, the following should be true:

- The store directory path is canonical: no prefix of the path (i.e. path of the first *n* path segments) points to a symlink.
  In other words, the store directory can be looked up from the store directory path without following any symlinks.
  (This condition is a separate condition in addition to the "lexical canonicity" described above, which is a property of just the path itself.
  This (regular) "canonicity" is a property about the path and the filesystem it navigates jointly.)

  > **Note**
  >
  > The [`allow-symlinked-store`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-allow-symlinked-store) setting can be used to relax this requirement.

- The store directory path in fact points to a directory.

- The store directory contains, for every store object in the store, the [file system object] of that store object at the (rendered) [store path base name].
  The permissions and other metadata for these files in the store directory is in the normal form described in [Exposing in OS file systems](./file-system-object/os-file-system.md).

The above properties mean that the following file accesses will work.
Suppose we have a store available on the file system per the above rules, and `b6gvzjyb2pg0kjfwrjmg1vfhh54ad73z-firefox-33.1` is the store path base name of a store object in that store.

- Suppose that the store directory (path) is `/foo/bar`.
  Then, `/foo/bar/b6gvzjyb2pg0kjfwrjmg1vfhh54ad73z-firefox-33.1` exists and is the file system object of that store object.

- Suppose that we don't know what the store directory path of the store is, but we do have a capability `storeDir` to the store directory on the file system.
  (This would be a "file descriptor" on Unix, or a "file handle" on Windows.)
  Then (using the Unix notation for this):
  ```
  openat(storeDir, "b6gvzjyb2pg0kjfwrjmg1vfhh54ad73z-firefox-33.1", O_NOFOLLOW)
  ```
  will succeed (so long as the file system object is not a symlink), and the yielded capability will point to the file system object of that store object.

  (The behavior for symlinks is harder to specify because of limitations in POSIX.)

## Related cairns

- [[nix-reference]]
