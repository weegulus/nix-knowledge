+++
name = "nix-setting-eval-cores"
description = "nix.conf setting eval-cores -- The number of threads used to evaluate Nix expressions."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-eval-cores"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: eval-cores

`eval-cores = ...` in nix.conf, `--eval-cores` / `--option eval-cores ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | yes | `1` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (determinate 3.24.5-main.59ec5e4)

The number of threads used to evaluate Nix expressions. This currently affects the following commands:

* `nix search`
* `nix flake check`
* `nix flake show`
* `nix eval --json`
* Any evaluation that uses `builtins.parallel`

The value `0` causes Nix to use all available CPU cores in the system.

Note that enabling the debugger (`--debugger`) disables multi-threaded evaluation.
