+++
name = "nix-setting-jobserver-slots"
description = "nix.conf setting jobserver-slots -- The number of build slots in the `jobserver` pool."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-jobserver-slots"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: jobserver-slots

`jobserver-slots = ...` in nix.conf, `--jobserver-slots` / `--option jobserver-slots ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `0` |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (nix 2.35.6+jobserver (live))

The number of build slots in the [`jobserver`](#conf-jobserver) pool. If set to `0`, nix uses the number of CPU cores.
