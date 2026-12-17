+++
name = "nix-setting-bash-prompt-prefix"
description = "nix.conf setting bash-prompt-prefix -- Prefix prepended to the `PS1` environment variable in `nix develop` shells."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-bash-prompt-prefix"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: bash-prompt-prefix

`bash-prompt-prefix = ...` in nix.conf, `--bash-prompt-prefix` / `--option bash-prompt-prefix ...` on the command line.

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

Prefix prepended to the `PS1` environment variable in `nix develop` shells.
