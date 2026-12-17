+++
name = "nix-setting-commit-lockfile-summary"
description = "nix.conf setting commit-lockfile-summary -- The commit summary to use when committing changed flake lock files."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-commit-lockfile-summary"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: commit-lockfile-summary

`commit-lockfile-summary = ...` in nix.conf, `--commit-lockfile-summary` / `--option commit-lockfile-summary ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | yes | `""` | `flakes` |
| lix 2.96.0 | yes | `""` | `flakes` |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (lix 2.95.4, lix 2.96.0)

The commit summary to use when committing changed flake lock files. If
empty, the summary is generated based on the action performed.
