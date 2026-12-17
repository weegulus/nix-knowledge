+++
name = "nix-setting-filetransfer-retry-delay-rate-limited"
description = "nix.conf setting filetransfer-retry-delay-rate-limited -- Initial delay in milliseconds before retrying a file transfer that failed with a rate-limit response (HTTP 429 or 503)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-filetransfer-retry-delay-rate-limited"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: filetransfer-retry-delay-rate-limited

`filetransfer-retry-delay-rate-limited = ...` in nix.conf, `--filetransfer-retry-delay-rate-limited` / `--option filetransfer-retry-delay-rate-limited ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `5000` |  |
| nix 2.36.0 | yes | `5000` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `5000` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `5000` |  |
| nixdram 2.36.0-4 | yes | `5000` |  |
| nixsuper 2.35.0pre-b327961 | yes | `5000` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Initial delay in milliseconds before retrying a file transfer that
failed with a rate-limit response (HTTP 429 or 503). The delay doubles
with each subsequent attempt.

Servers may send a `Retry-After` header specifying a longer delay;
when present, Nix respects the larger of the two values.
