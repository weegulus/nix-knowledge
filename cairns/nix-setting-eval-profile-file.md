+++
name = "nix-setting-eval-profile-file"
description = "nix.conf setting eval-profile-file -- Specifies the file where evaluation profile is saved."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-eval-profile-file"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: eval-profile-file

`eval-profile-file = ...` in nix.conf, `--eval-profile-file` / `--option eval-profile-file ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `"nix.profile"` |  |
| nix 2.36.0 | yes | `"nix.profile"` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `"nix.profile"` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `"nix.profile"` |  |
| nixdram 2.36.0-4 | yes | `"nix.profile"` |  |
| nixsuper 2.35.0pre-b327961 | yes | `"nix.profile"` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Specifies the file where [evaluation profile](#conf-eval-profiler) is saved.
