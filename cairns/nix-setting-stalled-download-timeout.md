+++
name = "nix-setting-stalled-download-timeout"
description = "nix.conf setting stalled-download-timeout -- The timeout (in seconds) for receiving data from servers during download."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-stalled-download-timeout"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: stalled-download-timeout

`stalled-download-timeout = ...` in nix.conf, `--stalled-download-timeout` / `--option stalled-download-timeout ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `300` |  |
| nix 2.36.0 | yes | `300` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `300` |  |
| lix 2.95.4 | yes | `300` |  |
| lix 2.96.0 | yes | `300` |  |
| manix 2.37.0pre-5cc4538 | yes | `300` |  |
| nixdram 2.36.0-4 | yes | `300` |  |
| nixsuper 2.35.0pre-b327961 | yes | `300` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

The timeout (in seconds) for receiving data from servers
during download. Nix cancels idle downloads after this
timeout's duration.

## doc (determinate 3.24.5-main.59ec5e4)

The timeout (in seconds) for receiving data from servers
during download. Nix cancels idle downloads after this
timeout's duration.

This also limits how long a transfer waits for a connection
to become available if no other transfer sends or receives
any data in the meantime.

## doc (lix 2.95.4, lix 2.96.0)

The timeout (in seconds) for receiving data from servers
during download. Lix cancels idle downloads after this
timeout's duration.
