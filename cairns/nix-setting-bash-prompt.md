+++
name = "nix-setting-bash-prompt"
description = "nix.conf setting bash-prompt -- The bash prompt (`PS1`) in `nix develop` shells."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-bash-prompt"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: bash-prompt

`bash-prompt = ...` in nix.conf, `--bash-prompt` / `--option bash-prompt ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `""` |  |
| nix 2.36.0 | yes | `""` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `""` |  |
| lix 2.95.4 | yes | `""` | `nix-command` |
| lix 2.96.0 | yes | `""` | `nix-command` |
| manix 2.37.0pre-5cc4538 | yes | `""` |  |
| nixdram 2.36.0-4 | yes | `""` |  |
| nixsuper 2.35.0pre-b327961 | yes | `""` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

The bash prompt (`PS1`) in `nix develop` shells.
