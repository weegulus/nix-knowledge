+++
name = "nix-setting-filetransfer-retry-attempts"
description = "nix.conf setting filetransfer-retry-attempts -- The number of times Nix attempts a file transfer (download or upload) before giving up."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-filetransfer-retry-attempts", "download-attempts"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: filetransfer-retry-attempts

`filetransfer-retry-attempts = ...` in nix.conf, `--filetransfer-retry-attempts` / `--option filetransfer-retry-attempts ...` on the command line.

aliases: `download-attempts`

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `5` |  |
| nix 2.36.0 | yes | `5` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `5` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `5` |  |
| nixdram 2.36.0-4 | yes | `5` |  |
| nixsuper 2.35.0pre-b327961 | yes | `5` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

The number of times Nix attempts a file transfer (download
or upload) before giving up. Retries apply to transient
failures: connection-level errors, HTTP 408, 429, and most
5xx responses. Authentication failures (401/403/407),
404/410, and other 4xx responses are not retried.
