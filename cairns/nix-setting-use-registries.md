+++
name = "nix-setting-use-registries"
description = "nix.conf setting use-registries -- Whether to use flake registries to resolve flake references."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-use-registries"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: use-registries

`use-registries = ...` in nix.conf, `--use-registries` / `--option use-registries ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `true` | `flakes` |
| nix 2.36.0 | yes | `true` | `flakes` |
| determinate 3.24.5-main.59ec5e4 | yes | `true` |  |
| lix 2.95.4 | yes | `true` | `flakes` |
| lix 2.96.0 | yes | `true` | `flakes` |
| manix 2.37.0pre-5cc4538 | yes | `true` | `flakes` |
| nixdram 2.36.0-4 | yes | `true` | `flakes` |
| nixsuper 2.35.0pre-b327961 | yes | `true` | `flakes` |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Whether to use flake registries to resolve flake references.
