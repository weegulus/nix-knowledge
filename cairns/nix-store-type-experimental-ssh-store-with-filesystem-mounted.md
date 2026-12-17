+++
name = "nix-store-type-experimental-ssh-store-with-filesystem-mounted"
description = "store type Experimental SSH Store with filesystem mounted (mounted-ssh-ng://[username@]hostname) -- Store URL format: `mounted-ssh-ng://[username@]hostname` Experimental store type that allows full access to a Nix store on a remote machine, and additionally requires that store be mounted in the l..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-store"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# store type: Experimental SSH Store with filesystem mounted

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes, needs `mounted-ssh-store` |
| nix 2.36.0 | yes, needs `mounted-ssh-store` |
| determinate 3.24.5-main.59ec5e4 | yes, needs `mounted-ssh-store` |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | yes, needs `mounted-ssh-store` |
| nixdram 2.36.0-4 | yes, needs `mounted-ssh-store` |
| nixsuper 2.35.0pre-b327961 | yes, needs `mounted-ssh-store` |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

**Store URL format**: `mounted-ssh-ng://[username@]hostname`

Experimental store type that allows full access to a Nix store on a remote machine,
and additionally requires that store be mounted in the local file system.

The mounting of that store is not managed by Nix, and must by managed manually.
It could be accomplished with SSHFS or NFS, for example.

The local file system is used to optimize certain operations.
For example, rather than serializing Nix archives and sending over the Nix channel,
we can directly access the file system data via the mount-point.

The local file system is also used to make certain operations possible that wouldn't otherwise be.
For example, persistent GC roots can be created if they reside on the same file system as the remote store:
the remote side will create the symlinks necessary to avoid race conditions.

## store settings

- `base64-ssh-public-host-key` (nix 2.35.6+jobserver (live): `""`, nix 2.36.0: `""`, determinate 3.24.5-main.59ec5e4: `""`, manix 2.37.0pre-5cc4538: `""`, nixdram 2.36.0-4: `""`, nixsuper 2.35.0pre-b327961: `""`): The public host key of the remote machine.
- `compress` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Whether to enable SSH compression.
- `log` (nix 2.35.6+jobserver (live): `"/nix/var/log/nix"`, nix 2.36.0: `"/nix/var/log/nix"`, determinate 3.24.5-main.59ec5e4: `"/nix/var/log/nix"`, manix 2.37.0pre-5cc4538: `"/nix/var/log/nix"`, nixdram 2.36.0-4: `"/nix/var/log/nix"`, nixsuper 2.35.0pre-b327961: `"/nix/var/log/nix"`): Directory where Nix stores log files. Defaults to `NIX_LOG_DIR` when `root` is not set.
- `max-connection-age` (nix 2.35.6+jobserver (live): `4294967295`, nix 2.36.0: `4294967295`, determinate 3.24.5-main.59ec5e4: `4294967295`, manix 2.37.0pre-5cc4538: `4294967295`, nixdram 2.36.0-4: `4294967295`, nixsuper 2.35.0pre-b327961: `4294967295`): Maximum age of a connection before it is closed.
- `max-connections` (nix 2.35.6+jobserver (live): `1`, nix 2.36.0: `1`, determinate 3.24.5-main.59ec5e4: `64`, manix 2.37.0pre-5cc4538: `1`, nixdram 2.36.0-4: `1`, nixsuper 2.35.0pre-b327961: `1`): Maximum number of concurrent connections to the Nix daemon.
- `path-info-cache-size` (nix 2.35.6+jobserver (live): `65536`, nix 2.36.0: `65536`, determinate 3.24.5-main.59ec5e4: `65536`, manix 2.37.0pre-5cc4538: `65536`, nixdram 2.36.0-4: `65536`, nixsuper 2.35.0pre-b327961: `65536`): Size of the in-memory store path metadata cache.
- `priority` (nix 2.35.6+jobserver (live): `0`, nix 2.36.0: `0`, determinate 3.24.5-main.59ec5e4: `0`, manix 2.37.0pre-5cc4538: `0`, nixdram 2.36.0-4: `0`, nixsuper 2.35.0pre-b327961: `0`): Priority of this store when used as a substituter. A lower value means a higher priority.
- `real` (nix 2.35.6+jobserver (live): `"/nix/store"`, nix 2.36.0: `"/nix/store"`, determinate 3.24.5-main.59ec5e4: `"/nix/store"`, manix 2.37.0pre-5cc4538: `"/nix/store"`, nixdram 2.36.0-4: `"/nix/store"`, nixsuper 2.35.0pre-b327961: `"/nix/store"`): Physical path of the Nix store. Defaults to `store` when `root` is not set.
- `remote-program` (nix 2.35.6+jobserver (live): `["nix-daemon"]`, nix 2.36.0: `["nix-daemon"]`, determinate 3.24.5-main.59ec5e4: `["nix-daemon"]`, manix 2.37.0pre-5cc4538: `["nix-daemon"]`, nixdram 2.36.0-4: `["nix-daemon"]`, nixsuper 2.35.0pre-b327961: `["nix-daemon"]`): Path to the `nix-daemon` executable on the remote machine.
- `remote-store` (nix 2.35.6+jobserver (live): `""`, nix 2.36.0: `""`, determinate 3.24.5-main.59ec5e4: `""`, manix 2.37.0pre-5cc4538: `""`, nixdram 2.36.0-4: `""`, nixsuper 2.35.0pre-b327961: `""`): Store URL to be used on the remote machine. The default is `auto` (i.e. use the Nix daemon or `/nix/store` directly).
- `root` (nix 2.35.6+jobserver (live): `null`, nix 2.36.0: `null`, determinate 3.24.5-main.59ec5e4: `null`, manix 2.37.0pre-5cc4538: `null`, nixdram 2.36.0-4: `null`, nixsuper 2.35.0pre-b327961: `null`): Directory prefixed to all other paths.
- `ssh-key` (nix 2.35.6+jobserver (live): `null`, nix 2.36.0: `null`, determinate 3.24.5-main.59ec5e4: `null`, manix 2.37.0pre-5cc4538: `null`, nixdram 2.36.0-4: `null`, nixsuper 2.35.0pre-b327961: `null`): Path to the SSH private key used to authenticate to the remote machine.
- `state` (nix 2.35.6+jobserver (live): `"/nix/var/nix"`, nix 2.36.0: `"/nix/var/nix"`, determinate 3.24.5-main.59ec5e4: `"/nix/var/nix"`, manix 2.37.0pre-5cc4538: `"/nix/var/nix"`, nixdram 2.36.0-4: `"/nix/var/nix"`, nixsuper 2.35.0pre-b327961: `"/nix/var/nix"`): Directory where Nix stores state. Defaults to `NIX_STATE_DIR` when `root` is not set.
- `store` (nix 2.35.6+jobserver (live): `"/nix/store"`, nix 2.36.0: `"/nix/store"`, determinate 3.24.5-main.59ec5e4: `"/nix/store"`, manix 2.37.0pre-5cc4538: `"/nix/store"`, nixdram 2.36.0-4: `"/nix/store"`, nixsuper 2.35.0pre-b327961: `"/nix/store"`): Logical location of the Nix store, usually `/nix/store`. Defaults to `NIX_STORE_DIR` if unset. Note that you can only copy store paths between stores if they have the same `store` setting.
- `system-features` (nix 2.35.6+jobserver (live): `["benchmark", "big-parallel", "kvm", "nixos-test"]`, nix 2.36.0: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, determinate 3.24.5-main.59ec5e4: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, manix 2.37.0pre-5cc4538: `["benchmark", "big-parallel", "builder-rpc-v0", "ca-derivations", "kvm", "nixos-test"]`, nixdram 2.36.0-4: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, nixsuper 2.35.0pre-b327961: `["benchmark", "big-parallel", "kvm", "nixos-test"]`): Optional system features available on the system this store uses to build derivations. Example: `"kvm"`
- `trusted` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Whether paths from this store can be used as substitutes even if they are not signed by a key listed in the `trusted-public-keys` setting.
- `want-mass-query` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Whether this store can be queried efficiently for path validity when used as a substituter.
