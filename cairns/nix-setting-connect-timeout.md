+++
name = "nix-setting-connect-timeout"
description = "nix.conf setting connect-timeout -- The timeout (in seconds) for establishing connections in the binary cache substituter."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-connect-timeout"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: connect-timeout

`connect-timeout = ...` in nix.conf, `--connect-timeout` / `--option connect-timeout ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `15` |  |
| nix 2.36.0 | yes | `15` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `15` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `15` |  |
| nixdram 2.36.0-4 | yes | `15` |  |
| nixsuper 2.35.0pre-b327961 | yes | `15` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

The timeout (in seconds) for establishing connections in the
binary cache substituter. It corresponds to `curl`’s
`--connect-timeout` option. A value of 0 means no limit.
