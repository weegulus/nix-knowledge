+++
name = "nix-setting-use-case-hack"
description = "nix.conf setting use-case-hack -- Whether to enable a macOS-specific hack for dealing with file name case collisions."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-use-case-hack"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: use-case-hack

`use-case-hack = ...` in nix.conf, `--use-case-hack` / `--option use-case-hack ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `false` |  |
| nix 2.36.0 | yes | `false` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | yes | `false` |  |
| lix 2.96.0 | yes | `false` |  |
| manix 2.37.0pre-5cc4538 | yes | `false` |  |
| nixdram 2.36.0-4 | yes | `false` |  |
| nixsuper 2.35.0pre-b327961 | yes | `false` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Whether to enable a macOS-specific hack for dealing with file name case collisions.

## doc (lix 2.95.4, lix 2.96.0)

Whether to enable a Darwin-specific hack for dealing with file name collisions.
