+++
name = "nix-setting-initial-connect-timeout"
description = "nix.conf setting initial-connect-timeout -- The timeout for the first attempt to establish connections for file transfers such as tarball fetches or binary cache substitutions in seconds."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-initial-connect-timeout"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: initial-connect-timeout

`initial-connect-timeout = ...` in nix.conf, `--initial-connect-timeout` / `--option initial-connect-timeout ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | yes | `5` |  |
| lix 2.96.0 | yes | `5` |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (lix 2.95.4, lix 2.96.0)

The timeout for the first attempt to establish connections for file transfers
such as tarball fetches or binary cache substitutions in seconds.

Lix increases the timeout per failed attempt via exponential backoff.
For attempt `i` (starting at `0`) the timeout is determined by

    timeout := min(max_connect_timeout, initial_connect_timeout * 2^i)

The value is capped by the option [`max-connect-timeout`](#conf-max-connect-timeout).

The option [`download-attempts`](#conf-download-attempts) controls how many
attempts to download a file there are before giving up.
