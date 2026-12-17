+++
name = "nix-setting-eval-cache"
description = "nix.conf setting eval-cache -- Whether to use the flake evaluation cache."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-eval-cache"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: eval-cache

`eval-cache = ...` in nix.conf, `--eval-cache` / `--option eval-cache ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `true` |  |
| nix 2.36.0 | yes | `true` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `true` |  |
| lix 2.95.4 | yes | `true` |  |
| lix 2.96.0 | yes | `true` |  |
| manix 2.37.0pre-5cc4538 | yes | `true` |  |
| nixdram 2.36.0-4 | yes | `true` |  |
| nixsuper 2.35.0pre-b327961 | yes | `true` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Whether to use the flake evaluation cache.
Certain commands won't have to evaluate when invoked for the second time with a particular version of a flake.
Intermediate results are not cached.

## doc (lix 2.95.4, lix 2.96.0)

Whether to use the flake evaluation cache.
