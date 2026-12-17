+++
name = "nix-setting-session-id"
description = "nix.conf setting session-id -- An identifier for the current Nix session, which is included in JSON log output to allow grouping of log messages from the same session."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-session-id"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: session-id

`session-id = ...` in nix.conf, `--session-id` / `--option session-id ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | yes | `""` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (determinate 3.24.5-main.59ec5e4)

An identifier for the current Nix session, which is included in JSON log output to
allow grouping of log messages from the same session. This defaults to a random UUID.
