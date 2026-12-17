+++
name = "nix-setting-filetransfer-retry-delay"
description = "nix.conf setting filetransfer-retry-delay -- Initial delay in milliseconds before retrying a failed file transfer (download or upload)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-filetransfer-retry-delay"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: filetransfer-retry-delay

`filetransfer-retry-delay = ...` in nix.conf, `--filetransfer-retry-delay` / `--option filetransfer-retry-delay ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `100` |  |
| nix 2.36.0 | yes | `100` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `100` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `100` |  |
| nixdram 2.36.0-4 | yes | `100` |  |
| nixsuper 2.35.0pre-b327961 | yes | `100` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Initial delay in milliseconds before retrying a failed file transfer
(download or upload). The delay doubles with each subsequent attempt
(exponential backoff) and is subject to random jitter (see
`filetransfer-retry-jitter`).
