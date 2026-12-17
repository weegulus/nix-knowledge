+++
name = "nix-setting-log-lines"
description = "nix.conf setting log-lines -- The number of lines of the tail of the log to show if a build fails."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-log-lines"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: log-lines

`log-lines = ...` in nix.conf, `--log-lines` / `--option log-lines ...` on the command line.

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

The number of lines of the tail of the log to show if a build fails.
