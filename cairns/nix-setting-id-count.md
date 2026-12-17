+++
name = "nix-setting-id-count"
description = "nix.conf setting id-count -- The number of UIDs/GIDs to use for dynamic ID allocation."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-id-count"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: id-count

`id-count = ...` in nix.conf, `--id-count` / `--option id-count ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `8388608` |  |
| nix 2.36.0 | yes | `8388608` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `8388608` |  |
| lix 2.95.4 | yes | `8388608` | `auto-allocate-uids` |
| lix 2.96.0 | yes | `8388608` | `auto-allocate-uids` |
| manix 2.37.0pre-5cc4538 | yes | `8388608` |  |
| nixdram 2.36.0-4 | yes | `8388608` |  |
| nixsuper 2.35.0pre-b327961 | yes | `8388608` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

The number of UIDs/GIDs to use for dynamic ID allocation.
