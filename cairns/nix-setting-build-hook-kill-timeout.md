+++
name = "nix-setting-build-hook-kill-timeout"
description = "nix.conf setting build-hook-kill-timeout -- How long to wait in milliseconds for build hooks to exit on interrupt before sending SIGKILL."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-build-hook-kill-timeout"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: build-hook-kill-timeout

`build-hook-kill-timeout = ...` in nix.conf, `--build-hook-kill-timeout` / `--option build-hook-kill-timeout ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | yes | `500` |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `500` |  |
| nixdram 2.36.0-4 | yes | `500` |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4)

How long to wait in milliseconds for build hooks to exit on interrupt before sending SIGKILL.
