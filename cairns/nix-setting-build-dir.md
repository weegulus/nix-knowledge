+++
name = "nix-setting-build-dir"
description = "nix.conf setting build-dir -- Override the `build-dir` store setting for all stores that have this setting."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-build-dir"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: build-dir

`build-dir = ...` in nix.conf, `--build-dir` / `--option build-dir ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `null` |  |
| nix 2.36.0 | yes | `null` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `null` |  |
| lix 2.95.4 | yes | `"/nix/var/nix/b"` |  |
| lix 2.96.0 | yes | `"/nix/var/nix/b"` |  |
| manix 2.37.0pre-5cc4538 | yes | `null` |  |
| nixdram 2.36.0-4 | yes | `null` |  |
| nixsuper 2.35.0pre-b327961 | yes | `null` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Override the `build-dir` store setting for all stores that have this setting.

See also the per-store [`build-dir`](https://nix.dev/manual/nix/latest/store/types/local-store.html#store-local-store-build-dir) setting.

## doc (lix 2.95.4, lix 2.96.0)

The directory on the host, in which derivations' temporary build directories are created.

If not set, Lix will use the `b` subdirectory of its configured state directory.
Lix will create this directory automatically with suitable permissions if it does not
exist, otherwise its permissions must allow all users to traverse the directory (i.e.
it must have `o+x` set, in unix parlance) for non-sandboxed builds to work correctly.

This is also the location where [`--keep-failed`](https://docs.lix.systems/manual/lix/stable/command-ref/opt-common.html#opt-keep-failed) leaves its files.

If Nix runs without sandbox, or if the platform does not support sandboxing with bind mounts (e.g. macOS), then the [`builder`](https://docs.lix.systems/manual/lix/stable/language/derivations.html#attr-builder)'s environment will contain this directory, instead of the virtual location [`sandbox-build-dir`](#conf-sandbox-build-dir).

> Important:
>
> `build-dir` must not be set to a world-writable directory. Placing temporary build
> directories in a world-writable place allows other users to access or modify build
> data that is currently in use. This alone is merely an impurity, but combined with
> another factor this has allowed malicious derivations to escape the build sandbox.
