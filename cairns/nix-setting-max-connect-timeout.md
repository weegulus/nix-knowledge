+++
name = "nix-setting-max-connect-timeout"
description = "nix.conf setting max-connect-timeout -- The maximum timeout for establishing connections for file transfers such as tarball fetches or binary cache substitutions in seconds."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-max-connect-timeout", "connect-timeout"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: max-connect-timeout

`max-connect-timeout = ...` in nix.conf, `--max-connect-timeout` / `--option max-connect-timeout ...` on the command line.

aliases: `connect-timeout`

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | yes | `300` |  |
| lix 2.96.0 | yes | `300` |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (lix 2.95.4, lix 2.96.0)

The maximum timeout for establishing connections for file transfers
such as tarball fetches or binary cache substitutions in seconds.
This is the maximum value Lix
sets for `curl`'s `--connect-timeout` option.

See [`initial-connect-timeout`](#conf-initial-connect-timeout)
for further information.
