+++
name = "nix-setting-filetransfer-retry-max-delay"
description = "nix.conf setting filetransfer-retry-max-delay -- Ceiling on the exponential backoff delay in milliseconds."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-filetransfer-retry-max-delay"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: filetransfer-retry-max-delay

`filetransfer-retry-max-delay = ...` in nix.conf, `--filetransfer-retry-max-delay` / `--option filetransfer-retry-max-delay ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `60000` |  |
| nix 2.36.0 | yes | `60000` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `60000` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `60000` |  |
| nixdram 2.36.0-4 | yes | `60000` |  |
| nixsuper 2.35.0pre-b327961 | yes | `60000` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Ceiling on the exponential backoff delay in milliseconds. This does not
cap server-provided `Retry-After` values, which are honored as-is.
