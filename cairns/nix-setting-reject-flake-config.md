+++
name = "nix-setting-reject-flake-config"
description = "nix.conf setting reject-flake-config -- Whether to reject nix configuration from a flake without prompting."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-reject-flake-config"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: reject-flake-config

`reject-flake-config = ...` in nix.conf, `--reject-flake-config` / `--option reject-flake-config ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `false` | `flakes` |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | yes | `false` | `flakes` |

## doc (manix 2.37.0pre-5cc4538, nixsuper 2.35.0pre-b327961)

Whether to reject nix configuration from a flake without prompting.
