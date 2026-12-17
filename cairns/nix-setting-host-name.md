+++
name = "nix-setting-host-name"
description = "nix.conf setting host-name -- The name of this host for recording build provenance."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-host-name"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: host-name

`host-name = ...` in nix.conf, `--host-name` / `--option host-name ...` on the command line.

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

The name of this host for recording build provenance. If unset, the Unix host name is used.
