+++
name = "nix-setting-trace-verbose"
description = "nix.conf setting trace-verbose -- Whether `builtins.traceVerbose` should trace its first argument when evaluated."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-trace-verbose"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: trace-verbose

`trace-verbose = ...` in nix.conf, `--trace-verbose` / `--option trace-verbose ...` on the command line.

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

Whether `builtins.traceVerbose` should trace its first argument when evaluated.
