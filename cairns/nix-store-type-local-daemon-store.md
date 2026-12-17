+++
name = "nix-store-type-local-daemon-store"
description = "store type Local Daemon Store (daemon) -- Store URL format: `daemon`, `unix://`*path* This store type accesses a Nix store by talking to a Nix daemon listening on the Unix domain socket *path*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-store"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# store type: Local Daemon Store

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

**Store URL format**: `daemon`, `unix://`*path*

This store type accesses a Nix store by talking to a Nix daemon
listening on the Unix domain socket *path*.

When *path* is not specified (i.e. the `daemon` pseudo-URL or bare `unix://`),
the socket path is determined as follows:

1. The [`NIX_DAEMON_SOCKET_PATH`] environment variable, if set.

2. Otherwise, `daemon-socket/socket` within the [`state`](#store-local-daemon-store-state) directory.

[`NIX_DAEMON_SOCKET_PATH`]: https://nix.dev/manual/nix/latest/command-ref/env-common.html#env-NIX_DAEMON_SOCKET_PATH

## doc (determinate 3.24.5-main.59ec5e4)

**Store URL format**: `daemon`, `unix://`*path*

This store type accesses a Nix store by talking to a Nix daemon
listening on the Unix domain socket *path*.

When *path* is not specified (i.e. the `daemon` pseudo-URL or bare `unix://`),
the socket path is determined as follows:

1. The [`NIX_DAEMON_SOCKET_PATH`] environment variable, if set.

2. Otherwise, `daemon-socket/socket` within the [`state`](#store-local-daemon-store-state) directory.

[`NIX_DAEMON_SOCKET_PATH`]: @docroot@/command-ref/env-common.md#env-NIX_DAEMON_SOCKET_PATH

## doc (lix 2.95.4, lix 2.96.0)

**Store URL format**: `daemon`, `unix://`*path*

This store type accesses a Nix store by talking to a Nix daemon
listening on the Unix domain socket *path*. The store pseudo-URL
`daemon` is equivalent to `unix:///nix/var/nix/daemon-socket?protocol=any`.

## store settings

- `log` (nix 2.35.6+jobserver (live): `"/nix/var/log/nix"`, nix 2.36.0: `"/nix/var/log/nix"`, determinate 3.24.5-main.59ec5e4: `"/nix/var/log/nix"`, lix 2.95.4: `"/nix/var/log/nix"`, lix 2.96.0: `"/nix/var/log/nix"`, manix 2.37.0pre-5cc4538: `"/nix/var/log/nix"`, nixdram 2.36.0-4: `"/nix/var/log/nix"`, nixsuper 2.35.0pre-b327961: `"/nix/var/log/nix"`): Directory where Nix stores log files. Defaults to `NIX_LOG_DIR` when `root` is not set.
- `max-connection-age` (nix 2.35.6+jobserver (live): `4294967295`, nix 2.36.0: `4294967295`, determinate 3.24.5-main.59ec5e4: `4294967295`, lix 2.95.4: `4294967295`, manix 2.37.0pre-5cc4538: `4294967295`, nixdram 2.36.0-4: `4294967295`, nixsuper 2.35.0pre-b327961: `4294967295`): Maximum age of a connection before it is closed.
- `max-connections` (nix 2.35.6+jobserver (live): `1`, nix 2.36.0: `1`, determinate 3.24.5-main.59ec5e4: `64`, lix 2.95.4: `1`, manix 2.37.0pre-5cc4538: `1`, nixdram 2.36.0-4: `1`, nixsuper 2.35.0pre-b327961: `1`): Maximum number of concurrent connections to the Nix daemon.
- `path-info-cache-size` (nix 2.35.6+jobserver (live): `65536`, nix 2.36.0: `65536`, determinate 3.24.5-main.59ec5e4: `65536`, lix 2.95.4: `65536`, lix 2.96.0: `65536`, manix 2.37.0pre-5cc4538: `65536`, nixdram 2.36.0-4: `65536`, nixsuper 2.35.0pre-b327961: `65536`): Size of the in-memory store path metadata cache.
- `priority` (nix 2.35.6+jobserver (live): `0`, nix 2.36.0: `0`, determinate 3.24.5-main.59ec5e4: `0`, lix 2.95.4: `0`, lix 2.96.0: `0`, manix 2.37.0pre-5cc4538: `0`, nixdram 2.36.0-4: `0`, nixsuper 2.35.0pre-b327961: `0`): Priority of this store when used as a substituter. A lower value means a higher priority.
- `protocol` (lix 2.95.4: `"legacy-combined"`, lix 2.96.0: `"legacy-combined"`): Space-or-comma-separated list of protocols to try to connect to, in preference order. Currently supported: - `legacy-combined` (default): legacy wire protocol using a single combined socket. The provided path will be used *unmodified* to locate the combined daemon socket. Also supports the special value `any` to try *all* known protocols using the provided path as the *base* directory for sockets. Unlike `legacy-combined` this will append a `/socket` to the given path when trying to connect with the legacy-combined protocol. Ignored unless a path is also present.
- `real` (nix 2.35.6+jobserver (live): `"/nix/store"`, nix 2.36.0: `"/nix/store"`, determinate 3.24.5-main.59ec5e4: `"/nix/store"`, lix 2.95.4: `"/nix/store"`, lix 2.96.0: `"/nix/store"`, manix 2.37.0pre-5cc4538: `"/nix/store"`, nixdram 2.36.0-4: `"/nix/store"`, nixsuper 2.35.0pre-b327961: `"/nix/store"`): Physical path of the Nix store. Defaults to `store` when `root` is not set.
- `root` (nix 2.35.6+jobserver (live): `null`, nix 2.36.0: `null`, determinate 3.24.5-main.59ec5e4: `null`, lix 2.95.4: `null`, lix 2.96.0: `null`, manix 2.37.0pre-5cc4538: `null`, nixdram 2.36.0-4: `null`, nixsuper 2.35.0pre-b327961: `null`): Directory prefixed to all other paths.
- `state` (nix 2.35.6+jobserver (live): `"/nix/var/nix"`, nix 2.36.0: `"/nix/var/nix"`, determinate 3.24.5-main.59ec5e4: `"/nix/var/nix"`, lix 2.95.4: `"/nix/var/nix"`, lix 2.96.0: `"/nix/var/nix"`, manix 2.37.0pre-5cc4538: `"/nix/var/nix"`, nixdram 2.36.0-4: `"/nix/var/nix"`, nixsuper 2.35.0pre-b327961: `"/nix/var/nix"`): Directory where Nix stores state. Defaults to `NIX_STATE_DIR` when `root` is not set.
- `store` (nix 2.35.6+jobserver (live): `"/nix/store"`, nix 2.36.0: `"/nix/store"`, determinate 3.24.5-main.59ec5e4: `"/nix/store"`, lix 2.95.4: `"/nix/store"`, lix 2.96.0: `"/nix/store"`, manix 2.37.0pre-5cc4538: `"/nix/store"`, nixdram 2.36.0-4: `"/nix/store"`, nixsuper 2.35.0pre-b327961: `"/nix/store"`): Logical location of the Nix store, usually `/nix/store`. Defaults to `NIX_STORE_DIR` if unset. Note that you can only copy store paths between stores if they have the same `store` setting.
- `system-features` (nix 2.35.6+jobserver (live): `["benchmark", "big-parallel", "kvm", "nixos-test"]`, nix 2.36.0: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, determinate 3.24.5-main.59ec5e4: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, lix 2.95.4: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, lix 2.96.0: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, manix 2.37.0pre-5cc4538: `["benchmark", "big-parallel", "builder-rpc-v0", "ca-derivations", "kvm", "nixos-test"]`, nixdram 2.36.0-4: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, nixsuper 2.35.0pre-b327961: `["benchmark", "big-parallel", "kvm", "nixos-test"]`): Optional system features available on the system this store uses to build derivations. Example: `"kvm"`
- `trusted` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, lix 2.95.4: `false`, lix 2.96.0: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Whether paths from this store can be used as substitutes even if they are not signed by a key listed in the `trusted-public-keys` setting.
- `want-mass-query` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, lix 2.95.4: `false`, lix 2.96.0: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Whether this store can be queried efficiently for path validity when used as a substituter.
