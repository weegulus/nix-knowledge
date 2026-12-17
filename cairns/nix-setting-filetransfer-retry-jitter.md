+++
name = "nix-setting-filetransfer-retry-jitter"
description = "nix.conf setting filetransfer-retry-jitter -- Whether to apply random jitter to retry delays."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-filetransfer-retry-jitter"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: filetransfer-retry-jitter

`filetransfer-retry-jitter = ...` in nix.conf, `--filetransfer-retry-jitter` / `--option filetransfer-retry-jitter ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `true` |  |
| nix 2.36.0 | yes | `true` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `true` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `true` |  |
| nixdram 2.36.0-4 | yes | `true` |  |
| nixsuper 2.35.0pre-b327961 | yes | `true` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Whether to apply random jitter to retry delays. When enabled, each
retry waits for a random duration between 0 and the computed delay
("full jitter"), which spreads out retry storms from many clients.

Disable for deterministic retry timing (primarily useful for tests).
