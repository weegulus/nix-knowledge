+++
name = "nix-setting-http-connections"
description = "nix.conf setting http-connections -- The maximum number of parallel TCP connections used to fetch files from binary caches and by other downloads."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-http-connections", "binary-caches-parallel-connections"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: http-connections

`http-connections = ...` in nix.conf, `--http-connections` / `--option http-connections ...` on the command line.

aliases: `binary-caches-parallel-connections`

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `25` |  |
| nix 2.36.0 | yes | `25` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `25` |  |
| lix 2.95.4 | yes | `25` |  |
| lix 2.96.0 | yes | `25` |  |
| manix 2.37.0pre-5cc4538 | yes | `25` |  |
| nixdram 2.36.0-4 | yes | `25` |  |
| nixsuper 2.35.0pre-b327961 | yes | `25` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

The maximum number of parallel TCP connections used to fetch
files from binary caches and by other downloads. It defaults
to 25. 0 means no limit.
