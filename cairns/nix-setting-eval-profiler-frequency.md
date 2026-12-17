+++
name = "nix-setting-eval-profiler-frequency"
description = "nix.conf setting eval-profiler-frequency -- Specifies the sampling rate in hertz for sampling evaluation profilers."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-eval-profiler-frequency"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: eval-profiler-frequency

`eval-profiler-frequency = ...` in nix.conf, `--eval-profiler-frequency` / `--option eval-profiler-frequency ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `99` |  |
| nix 2.36.0 | yes | `99` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `99` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `99` |  |
| nixdram 2.36.0-4 | yes | `99` |  |
| nixsuper 2.35.0pre-b327961 | yes | `99` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Specifies the sampling rate in hertz for sampling evaluation profilers.
Use `0` to sample the stack after each function call.
See [`eval-profiler`](#conf-eval-profiler).
