+++
name = "nix-store-type-local-store"
description = "store type Local Store (local) -- Store URL format: `local`, *root* This store type accesses a Nix store in the local filesystem directly (i.e."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-store"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# store type: Local Store

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

**Store URL format**: `local`, *root*

This store type accesses a Nix store in the local filesystem directly
(i.e. not via the Nix daemon). *root* is an absolute path that is
prefixed to other directories such as the Nix store directory. The
store pseudo-URL `local` denotes a store that uses `/` as its root
directory.

## Local chroot store {#chroot}

A local store that uses a *root* other than `/` is called a *local chroot
store*. With such stores, the store directory is "logically" still
`/nix/store`, so programs stored in them can only be built and
executed by `chroot`-ing into *root*. Chroot stores only support
building and running on Linux when [`mount namespaces`](https://man7.org/linux/man-pages/man7/mount_namespaces.7.html) and [`user namespaces`](https://man7.org/linux/man-pages/man7/user_namespaces.7.html) are
enabled.

For example, the following uses `/tmp/root` as the chroot environment
to build or download `nixpkgs#hello` and then execute it:

```console
# nix run --store /tmp/root nixpkgs#hello
Hello, world!
```

Here, the "physical" store location is `/tmp/root/nix/store`, and
Nix's store metadata is in `/tmp/root/nix/var/nix/db`.

It is also possible, but not recommended, to change the "logical"
location of the Nix store from its default of `/nix/store`. This makes
it impossible to use default substituters such as
`https://cache.nixos.org/`, and thus you may have to build everything
locally. Here is an example:

```console
# nix build --store 'local?store=/tmp/my-nix/store&state=/tmp/my-nix/state&log=/tmp/my-nix/log' nixpkgs#hello
```

## doc (lix 2.95.4, lix 2.96.0)

**Store URL format**: `local`, *root*

This store type accesses a Nix store in the local filesystem directly
(i.e. not via the Nix daemon). *root* is an absolute path that is
prefixed to other directories such as the Nix store directory. The
store pseudo-URL `local` denotes a store that uses `/` as its root
directory.

A store that uses a *root* other than `/` is called a *chroot
store*. With such stores, the store directory is "logically" still
`/nix/store`, so programs stored in them can only be built and
executed by `chroot`-ing into *root*. Chroot stores only support
building and running on Linux when [`mount namespaces`](https://man7.org/linux/man-pages/man7/mount_namespaces.7.html) and [`user namespaces`](https://man7.org/linux/man-pages/man7/user_namespaces.7.html) are
enabled.

For example, the following uses `/tmp/root` as the chroot environment
to build or download `nixpkgs#hello` and then execute it:

```console
# nix run --store /tmp/root nixpkgs#hello
Hello, world!
```

Here, the "physical" store location is `/tmp/root/nix/store`, and
Nix's store metadata is in `/tmp/root/nix/var/nix/db`.

It is also possible, but not recommended, to change the "logical"
location of the Nix store from its default of `/nix/store`. This makes
it impossible to use default substituters such as
`https://cache.nixos.org/`, and thus you may have to build everything
locally. Here is an example:

```console
# nix build --store 'local?store=/tmp/my-nix/store&state=/tmp/my-nix/state&log=/tmp/my-nix/log' nixpkgs#hello
```

## store settings

- `build-dir` (nix 2.35.6+jobserver (live): `null`, nix 2.36.0: `null`, determinate 3.24.5-main.59ec5e4: `null`, manix 2.37.0pre-5cc4538: `null`, nixdram 2.36.0-4: `null`, nixsuper 2.35.0pre-b327961: `null`): The directory on the host, in which derivations' temporary build directories are created. If not set, Nix will use the `builds` subdirectory of its configured state directory. Note that builds are often performed by the Nix daemon, so its `build-dir` applies. Nix will create this directory automatically with suitable permissions if it does not exist. Otherwise its permissions must allow all users to traverse the directory (i.e. it must have `o+x` set, in unix parlance) for non-sandboxed builds to work correctly. This is also the location where `--keep-failed` leaves its files. If Nix runs without sandbox, or if the platform does not support sandboxing with bind mounts (e.g. macOS), then the `builder`'s environment will contain this directory, instead of the virtual location `sandbox-build-dir`. Warning `build-dir` must not be set to a world-writable directory. Placing temporary build directories in a world-writable place allows other users to access or modify build data that is currently in use. This alone is merely an impurity, but combined with another factor this has allowed malicious derivations to escape the build sandbox. See also the global `build-dir` setting.
- `ignore-gc-delete-failure` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Whether to ignore failures when deleting items with the garbage collector. Normally the garbage collector will fail with an error if the nix daemon cannot delete a file, with this setting such errors will only be printed as warnings.
- `log` (nix 2.35.6+jobserver (live): `"/nix/var/log/nix"`, nix 2.36.0: `"/nix/var/log/nix"`, determinate 3.24.5-main.59ec5e4: `"/nix/var/log/nix"`, lix 2.95.4: `"/nix/var/log/nix"`, lix 2.96.0: `"/nix/var/log/nix"`, manix 2.37.0pre-5cc4538: `"/nix/var/log/nix"`, nixdram 2.36.0-4: `"/nix/var/log/nix"`, nixsuper 2.35.0pre-b327961: `"/nix/var/log/nix"`): Directory where Nix stores log files. Defaults to `NIX_LOG_DIR` when `root` is not set.
- `path-info-cache-size` (nix 2.35.6+jobserver (live): `65536`, nix 2.36.0: `65536`, determinate 3.24.5-main.59ec5e4: `65536`, lix 2.95.4: `65536`, lix 2.96.0: `65536`, manix 2.37.0pre-5cc4538: `65536`, nixdram 2.36.0-4: `65536`, nixsuper 2.35.0pre-b327961: `65536`): Size of the in-memory store path metadata cache.
- `priority` (nix 2.35.6+jobserver (live): `0`, nix 2.36.0: `0`, determinate 3.24.5-main.59ec5e4: `0`, lix 2.95.4: `0`, lix 2.96.0: `0`, manix 2.37.0pre-5cc4538: `0`, nixdram 2.36.0-4: `0`, nixsuper 2.35.0pre-b327961: `0`): Priority of this store when used as a substituter. A lower value means a higher priority.
- `read-only` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, lix 2.95.4: `false`, lix 2.96.0: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Allow this store to be opened when its database is on a read-only filesystem. Normally Nix attempts to open the store database in read-write mode, even for querying (when write access is not needed), causing it to fail if the database is on a read-only filesystem. Enable read-only mode to disable locking and open the SQLite database with the `immutable` parameter set. Warning Do not use this unless the filesystem is read-only. Using it when the filesystem is writable can cause incorrect query results or corruption errors if the database is changed by another process. While the filesystem the database resides on might appear to be read-only, consider whether another user or system might have write access to it.
- `real` (nix 2.35.6+jobserver (live): `"/nix/store"`, nix 2.36.0: `"/nix/store"`, determinate 3.24.5-main.59ec5e4: `"/nix/store"`, lix 2.95.4: `"/nix/store"`, lix 2.96.0: `"/nix/store"`, manix 2.37.0pre-5cc4538: `"/nix/store"`, nixdram 2.36.0-4: `"/nix/store"`, nixsuper 2.35.0pre-b327961: `"/nix/store"`): Physical path of the Nix store. Defaults to `store` when `root` is not set.
- `require-sigs` (nix 2.35.6+jobserver (live): `true`, nix 2.36.0: `true`, determinate 3.24.5-main.59ec5e4: `true`, lix 2.95.4: `true`, lix 2.96.0: `true`, manix 2.37.0pre-5cc4538: `true`, nixdram 2.36.0-4: `true`, nixsuper 2.35.0pre-b327961: `true`): Whether store paths copied into this store should have a trusted signature.
- `root` (nix 2.35.6+jobserver (live): `null`, nix 2.36.0: `null`, determinate 3.24.5-main.59ec5e4: `null`, lix 2.95.4: `null`, lix 2.96.0: `null`, manix 2.37.0pre-5cc4538: `null`, nixdram 2.36.0-4: `null`, nixsuper 2.35.0pre-b327961: `null`): Directory prefixed to all other paths.
- `state` (nix 2.35.6+jobserver (live): `"/nix/var/nix"`, nix 2.36.0: `"/nix/var/nix"`, determinate 3.24.5-main.59ec5e4: `"/nix/var/nix"`, lix 2.95.4: `"/nix/var/nix"`, lix 2.96.0: `"/nix/var/nix"`, manix 2.37.0pre-5cc4538: `"/nix/var/nix"`, nixdram 2.36.0-4: `"/nix/var/nix"`, nixsuper 2.35.0pre-b327961: `"/nix/var/nix"`): Directory where Nix stores state. Defaults to `NIX_STATE_DIR` when `root` is not set.
- `store` (nix 2.35.6+jobserver (live): `"/nix/store"`, nix 2.36.0: `"/nix/store"`, determinate 3.24.5-main.59ec5e4: `"/nix/store"`, lix 2.95.4: `"/nix/store"`, lix 2.96.0: `"/nix/store"`, manix 2.37.0pre-5cc4538: `"/nix/store"`, nixdram 2.36.0-4: `"/nix/store"`, nixsuper 2.35.0pre-b327961: `"/nix/store"`): Logical location of the Nix store, usually `/nix/store`. Defaults to `NIX_STORE_DIR` if unset. Note that you can only copy store paths between stores if they have the same `store` setting.
- `system-features` (nix 2.35.6+jobserver (live): `["benchmark", "big-parallel", "kvm", "nixos-test"]`, nix 2.36.0: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, determinate 3.24.5-main.59ec5e4: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, lix 2.95.4: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, lix 2.96.0: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, manix 2.37.0pre-5cc4538: `["benchmark", "big-parallel", "builder-rpc-v0", "ca-derivations", "kvm", "nixos-test"]`, nixdram 2.36.0-4: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, nixsuper 2.35.0pre-b327961: `["benchmark", "big-parallel", "kvm", "nixos-test"]`): Optional system features available on the system this store uses to build derivations. Example: `"kvm"`
- `trusted` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, lix 2.95.4: `false`, lix 2.96.0: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Whether paths from this store can be used as substitutes even if they are not signed by a key listed in the `trusted-public-keys` setting.
- `use-roots-daemon` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Whether to request garbage collector roots from an external daemon. When enabled, the garbage collector connects to a Unix domain socket at `<state-dir>``/gc-roots-socket/socket` to discover additional roots that should not be collected. This is useful when the Nix daemon runs without root privileges and cannot scan `/proc` for runtime roots. The daemon can be started with `nix store roots-daemon`.
- `want-mass-query` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, lix 2.95.4: `false`, lix 2.96.0: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Whether this store can be queried efficiently for path validity when used as a substituter.
