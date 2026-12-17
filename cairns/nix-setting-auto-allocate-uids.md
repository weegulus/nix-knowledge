+++
name = "nix-setting-auto-allocate-uids"
description = "nix.conf setting auto-allocate-uids -- Whether to select UIDs for builds automatically, instead of using the users in `build-users-group`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-auto-allocate-uids"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: auto-allocate-uids

`auto-allocate-uids = ...` in nix.conf, `--auto-allocate-uids` / `--option auto-allocate-uids ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `false` | `auto-allocate-uids` |
| nix 2.36.0 | yes | `false` | `auto-allocate-uids` |
| determinate 3.24.5-main.59ec5e4 | yes | `false` | `auto-allocate-uids` |
| lix 2.95.4 | yes | `false` | `auto-allocate-uids` |
| lix 2.96.0 | yes | `false` | `auto-allocate-uids` |
| manix 2.37.0pre-5cc4538 | yes | `false` | `auto-allocate-uids` |
| nixdram 2.36.0-4 | yes | `false` | `auto-allocate-uids` |
| nixsuper 2.35.0pre-b327961 | yes | `false` | `auto-allocate-uids` |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Whether to select UIDs for builds automatically, instead of using the
users in `build-users-group`.

UIDs are allocated starting at 872415232 (0x34000000) on Linux and 56930 on macOS.
