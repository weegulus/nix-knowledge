+++
name = "nix-setting-download-speed"
description = "nix.conf setting download-speed -- Specify the maximum transfer rate in kilobytes per second you want Nix to use for downloads."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-download-speed"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: download-speed

`download-speed = ...` in nix.conf, `--download-speed` / `--option download-speed ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `0` |  |
| nix 2.36.0 | yes | `0` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `0` |  |
| lix 2.95.4 | yes | `0` |  |
| lix 2.96.0 | yes | `0` |  |
| manix 2.37.0pre-5cc4538 | yes | `0` |  |
| nixdram 2.36.0-4 | yes | `0` |  |
| nixsuper 2.35.0pre-b327961 | yes | `0` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Specify the maximum transfer rate in kilobytes per second you want
Nix to use for downloads.

## doc (lix 2.95.4, lix 2.96.0)

Specify the maximum transfer rate in kilobytes per second you want
Lix to use for downloads.
