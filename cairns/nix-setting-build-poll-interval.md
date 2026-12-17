+++
name = "nix-setting-build-poll-interval"
description = "nix.conf setting build-poll-interval -- How often (in seconds) to poll for locks."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-build-poll-interval"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: build-poll-interval

`build-poll-interval = ...` in nix.conf, `--build-poll-interval` / `--option build-poll-interval ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `5` |  |
| nix 2.36.0 | yes | `5` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `5` |  |
| lix 2.95.4 | yes | `5` |  |
| lix 2.96.0 | yes | `5` |  |
| manix 2.37.0pre-5cc4538 | yes | `5` |  |
| nixdram 2.36.0-4 | yes | `5` |  |
| nixsuper 2.35.0pre-b327961 | yes | `5` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

How often (in seconds) to poll for locks.
