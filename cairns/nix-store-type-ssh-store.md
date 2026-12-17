+++
name = "nix-store-type-ssh-store"
description = "store type SSH Store (ssh://[username@]hostname[:port]) -- Store URL format: `ssh://[username@]hostname[:port]` This store type allows limited access to a remote store on another machine via SSH."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-store"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# store type: SSH Store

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

**Store URL format**: `ssh://[username@]hostname[:port]`

This store type allows limited access to a remote store on another
machine via SSH.

## doc (lix 2.95.4, lix 2.96.0)

**Store URL format**: `ssh://[username@]hostname[?port=42069]`

This store type allows limited access to a remote store on another
machine via SSH.

## store settings

- `base64-ssh-public-host-key` (nix 2.35.6+jobserver (live): `""`, nix 2.36.0: `""`, determinate 3.24.5-main.59ec5e4: `""`, lix 2.95.4: `""`, lix 2.96.0: `""`, manix 2.37.0pre-5cc4538: `""`, nixdram 2.36.0-4: `""`, nixsuper 2.35.0pre-b327961: `""`): The public host key of the remote machine.
- `compress` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, lix 2.95.4: `false`, lix 2.96.0: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Whether to enable SSH compression.
- `log-fd` (nix 2.35.6+jobserver (live): `-1`, nix 2.36.0: `-1`, determinate 3.24.5-main.59ec5e4: `-1`, manix 2.37.0pre-5cc4538: `-1`, nixdram 2.36.0-4: `-1`, nixsuper 2.35.0pre-b327961: `-1`): file descriptor to which SSH's stderr is connected
- `max-connections` (nix 2.35.6+jobserver (live): `1`, nix 2.36.0: `1`, determinate 3.24.5-main.59ec5e4: `1`, lix 2.95.4: `1`, manix 2.37.0pre-5cc4538: `1`, nixdram 2.36.0-4: `1`, nixsuper 2.35.0pre-b327961: `1`): Maximum number of concurrent SSH connections.
- `path-info-cache-size` (nix 2.35.6+jobserver (live): `65536`, nix 2.36.0: `65536`, determinate 3.24.5-main.59ec5e4: `65536`, lix 2.95.4: `65536`, lix 2.96.0: `65536`, manix 2.37.0pre-5cc4538: `65536`, nixdram 2.36.0-4: `65536`, nixsuper 2.35.0pre-b327961: `65536`): Size of the in-memory store path metadata cache.
- `port` (lix 2.95.4: `null`, lix 2.96.0: `null`): Port that should be used instead of the default on the remote machine.
- `priority` (nix 2.35.6+jobserver (live): `0`, nix 2.36.0: `0`, determinate 3.24.5-main.59ec5e4: `0`, lix 2.95.4: `0`, lix 2.96.0: `0`, manix 2.37.0pre-5cc4538: `0`, nixdram 2.36.0-4: `0`, nixsuper 2.35.0pre-b327961: `0`): Priority of this store when used as a substituter. A lower value means a higher priority.
- `remote-program` (nix 2.35.6+jobserver (live): `["nix-store"]`, nix 2.36.0: `["nix-store"]`, determinate 3.24.5-main.59ec5e4: `["nix-store"]`, lix 2.95.4: `"nix-store"`, lix 2.96.0: `"nix-store"`, manix 2.37.0pre-5cc4538: `["nix-store"]`, nixdram 2.36.0-4: `["nix-store"]`, nixsuper 2.35.0pre-b327961: `["nix-store"]`): Path to the `nix-store` executable on the remote machine.
- `remote-store` (nix 2.35.6+jobserver (live): `""`, nix 2.36.0: `""`, determinate 3.24.5-main.59ec5e4: `""`, lix 2.95.4: `""`, lix 2.96.0: `""`, manix 2.37.0pre-5cc4538: `""`, nixdram 2.36.0-4: `""`, nixsuper 2.35.0pre-b327961: `""`): Store URL to be used on the remote machine. The default is `auto` (i.e. use the Nix daemon or `/nix/store` directly).
- `ssh-key` (nix 2.35.6+jobserver (live): `null`, nix 2.36.0: `null`, determinate 3.24.5-main.59ec5e4: `null`, lix 2.95.4: `""`, lix 2.96.0: `""`, manix 2.37.0pre-5cc4538: `null`, nixdram 2.36.0-4: `null`, nixsuper 2.35.0pre-b327961: `null`): Path to the SSH private key used to authenticate to the remote machine.
- `store` (nix 2.35.6+jobserver (live): `"/nix/store"`, nix 2.36.0: `"/nix/store"`, determinate 3.24.5-main.59ec5e4: `"/nix/store"`, lix 2.95.4: `"/nix/store"`, lix 2.96.0: `"/nix/store"`, manix 2.37.0pre-5cc4538: `"/nix/store"`, nixdram 2.36.0-4: `"/nix/store"`, nixsuper 2.35.0pre-b327961: `"/nix/store"`): Logical location of the Nix store, usually `/nix/store`. Defaults to `NIX_STORE_DIR` if unset. Note that you can only copy store paths between stores if they have the same `store` setting.
- `system-features` (nix 2.35.6+jobserver (live): `["benchmark", "big-parallel", "kvm", "nixos-test"]`, nix 2.36.0: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, determinate 3.24.5-main.59ec5e4: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, lix 2.95.4: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, lix 2.96.0: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, manix 2.37.0pre-5cc4538: `["benchmark", "big-parallel", "builder-rpc-v0", "ca-derivations", "kvm", "nixos-test"]`, nixdram 2.36.0-4: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, nixsuper 2.35.0pre-b327961: `["benchmark", "big-parallel", "kvm", "nixos-test"]`): Optional system features available on the system this store uses to build derivations. Example: `"kvm"`
- `trusted` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, lix 2.95.4: `false`, lix 2.96.0: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Whether paths from this store can be used as substitutes even if they are not signed by a key listed in the `trusted-public-keys` setting.
- `want-mass-query` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, lix 2.95.4: `false`, lix 2.96.0: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Whether this store can be queried efficiently for path validity when used as a substituter.
