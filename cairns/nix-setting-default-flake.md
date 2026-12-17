+++
name = "nix-setting-default-flake"
description = "nix.conf setting default-flake -- The default flake URL when using the command line interface"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-default-flake"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: default-flake

`default-flake = ...` in nix.conf, `--default-flake` / `--option default-flake ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | yes | `""` |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (nixdram 2.36.0-4)

The default flake URL when using the command line interface
