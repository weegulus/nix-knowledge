+++
name = "nix-setting-start-id"
description = "nix.conf setting start-id -- The first UID and GID to use for dynamic ID allocation."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-start-id"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: start-id

`start-id = ...` in nix.conf, `--start-id` / `--option start-id ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `872415232` |  |
| nix 2.36.0 | yes | `872415232` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `872415232` |  |
| lix 2.95.4 | yes | `872415232` | `auto-allocate-uids` |
| lix 2.96.0 | yes | `872415232` | `auto-allocate-uids` |
| manix 2.37.0pre-5cc4538 | yes | `872415232` |  |
| nixdram 2.36.0-4 | yes | `872415232` |  |
| nixsuper 2.35.0pre-b327961 | yes | `872415232` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

The first UID and GID to use for dynamic ID allocation.
