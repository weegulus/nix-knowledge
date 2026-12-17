+++
name = "nix-setting-gc-reserved-space"
description = "nix.conf setting gc-reserved-space -- Amount of reserved disk space for the garbage collector."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-gc-reserved-space"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: gc-reserved-space

`gc-reserved-space = ...` in nix.conf, `--gc-reserved-space` / `--option gc-reserved-space ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `8388608` |  |
| nix 2.36.0 | yes | `8388608` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `8388608` |  |
| lix 2.95.4 | yes | `8388608` |  |
| lix 2.96.0 | yes | `8388608` |  |
| manix 2.37.0pre-5cc4538 | yes | `8388608` |  |
| nixdram 2.36.0-4 | yes | `8388608` |  |
| nixsuper 2.35.0pre-b327961 | yes | `8388608` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Amount of reserved disk space for the garbage collector.
