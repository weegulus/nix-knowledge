+++
name = "nix-store-type-dummy-store"
description = "store type Dummy Store (dummy://) -- Store URL format: `dummy://` This store type represents a store in memory."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-store"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# store type: Dummy Store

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

**Store URL format**: `dummy://`

This store type represents a store in memory.
Store objects can be read and written, but only so long as the store is open.
Once the store is closed, all data will be discarded.

It's useful when you want to use the Nix evaluator when no actual Nix store exists, e.g.

```console
# nix eval --store dummy:// --expr '1 + 2'
```

## doc (lix 2.95.4, lix 2.96.0)

**Store URL format**: `dummy://`

This store type represents a store that contains no store paths and
cannot be written to. It's useful when you want to use the Nix
evaluator when no actual Nix store exists, e.g.

```console
# nix eval --store dummy:// --expr '1 + 2'
```

## store settings

- `path-info-cache-size` (nix 2.35.6+jobserver (live): `65536`, nix 2.36.0: `65536`, determinate 3.24.5-main.59ec5e4: `65536`, lix 2.95.4: `65536`, lix 2.96.0: `65536`, manix 2.37.0pre-5cc4538: `65536`, nixdram 2.36.0-4: `65536`, nixsuper 2.35.0pre-b327961: `65536`): Size of the in-memory store path metadata cache.
- `priority` (nix 2.35.6+jobserver (live): `0`, nix 2.36.0: `0`, determinate 3.24.5-main.59ec5e4: `0`, lix 2.95.4: `0`, lix 2.96.0: `0`, manix 2.37.0pre-5cc4538: `0`, nixdram 2.36.0-4: `0`, nixsuper 2.35.0pre-b327961: `0`): Priority of this store when used as a substituter. A lower value means a higher priority.
- `read-only` (nix 2.35.6+jobserver (live): `true`, nix 2.36.0: `true`, determinate 3.24.5-main.59ec5e4: `true`, manix 2.37.0pre-5cc4538: `true`, nixdram 2.36.0-4: `true`, nixsuper 2.35.0pre-b327961: `true`): Make any sort of write fail instead of succeeding. No additional memory will be used, because no information needs to be stored.
- `store` (nix 2.35.6+jobserver (live): `"/nix/store"`, nix 2.36.0: `"/nix/store"`, determinate 3.24.5-main.59ec5e4: `"/nix/store"`, lix 2.95.4: `"/nix/store"`, lix 2.96.0: `"/nix/store"`, manix 2.37.0pre-5cc4538: `"/nix/store"`, nixdram 2.36.0-4: `"/nix/store"`, nixsuper 2.35.0pre-b327961: `"/nix/store"`): Logical location of the Nix store, usually `/nix/store`. Defaults to `NIX_STORE_DIR` if unset. Note that you can only copy store paths between stores if they have the same `store` setting.
- `system-features` (nix 2.35.6+jobserver (live): `["benchmark", "big-parallel", "kvm", "nixos-test"]`, nix 2.36.0: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, determinate 3.24.5-main.59ec5e4: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, lix 2.95.4: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, lix 2.96.0: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, manix 2.37.0pre-5cc4538: `["benchmark", "big-parallel", "builder-rpc-v0", "ca-derivations", "kvm", "nixos-test"]`, nixdram 2.36.0-4: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, nixsuper 2.35.0pre-b327961: `["benchmark", "big-parallel", "kvm", "nixos-test"]`): Optional system features available on the system this store uses to build derivations. Example: `"kvm"`
- `trusted` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, lix 2.95.4: `false`, lix 2.96.0: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Whether paths from this store can be used as substitutes even if they are not signed by a key listed in the `trusted-public-keys` setting.
- `want-mass-query` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, lix 2.95.4: `false`, lix 2.96.0: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Whether this store can be queried efficiently for path validity when used as a substituter.
