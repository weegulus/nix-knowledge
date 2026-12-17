+++
name = "nix-setting-run-diff-hook"
description = "nix.conf setting run-diff-hook -- If true, enable the execution of the `diff-hook` program."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-run-diff-hook"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: run-diff-hook

`run-diff-hook = ...` in nix.conf, `--run-diff-hook` / `--option run-diff-hook ...` on the command line.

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

If true, enable the execution of the `diff-hook` program.

When using the Nix daemon, `run-diff-hook` must be set in the
`nix.conf` configuration file, and cannot be passed at the command
line.
