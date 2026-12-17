+++
name = "nix-setting-commit-lock-file-summary"
description = "nix.conf setting commit-lock-file-summary -- The commit summary to use when committing changed flake lock files."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-commit-lock-file-summary", "commit-lockfile-summary"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: commit-lock-file-summary

`commit-lock-file-summary = ...` in nix.conf, `--commit-lock-file-summary` / `--option commit-lock-file-summary ...` on the command line.

aliases: `commit-lockfile-summary`

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `""` | `flakes` |
| nix 2.36.0 | yes | `""` | `flakes` |
| determinate 3.24.5-main.59ec5e4 | yes | `""` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `""` | `flakes` |
| nixdram 2.36.0-4 | yes | `""` | `flakes` |
| nixsuper 2.35.0pre-b327961 | yes | `""` | `flakes` |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

The commit summary to use when committing changed flake lock files. If
empty, the summary is generated based on the action performed.
