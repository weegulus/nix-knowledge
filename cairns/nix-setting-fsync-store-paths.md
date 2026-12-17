+++
name = "nix-setting-fsync-store-paths"
description = "nix.conf setting fsync-store-paths -- Whether to call `fsync()` on store paths before registering them, to flush them to disk."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-fsync-store-paths"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: fsync-store-paths

`fsync-store-paths = ...` in nix.conf, `--fsync-store-paths` / `--option fsync-store-paths ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `false` |  |
| nix 2.36.0 | yes | `false` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `false` |  |
| nixdram 2.36.0-4 | yes | `false` |  |
| nixsuper 2.35.0pre-b327961 | yes | `false` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Whether to call `fsync()` on store paths before registering them, to
flush them to disk. This improves robustness in case of system crashes,
but reduces performance. The default is `false`.
