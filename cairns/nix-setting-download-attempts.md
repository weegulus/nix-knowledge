+++
name = "nix-setting-download-attempts"
description = "nix.conf setting download-attempts -- How often Lix will attempt to download a file before giving up."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-download-attempts"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: download-attempts

`download-attempts = ...` in nix.conf, `--download-attempts` / `--option download-attempts ...` on the command line.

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

How often Lix will attempt to download a file before giving up.
