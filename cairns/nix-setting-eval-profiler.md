+++
name = "nix-setting-eval-profiler"
description = "nix.conf setting eval-profiler -- Enables evaluation profiling."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-eval-profiler"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: eval-profiler

`eval-profiler = ...` in nix.conf, `--eval-profiler` / `--option eval-profiler ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `"disabled"` |  |
| nix 2.36.0 | yes | `"disabled"` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `"disabled"` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `"disabled"` |  |
| nixdram 2.36.0-4 | yes | `"disabled"` |  |
| nixsuper 2.35.0pre-b327961 | yes | `"disabled"` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Enables evaluation profiling. The following modes are supported:

* `flamegraph` stack sampling profiler. Outputs folded format, one line per stack (suitable for `flamegraph.pl` and compatible tools).

Use [`eval-profile-file`](#conf-eval-profile-file) to specify where the profile is saved.

See [Using the `eval-profiler`](https://nix.dev/manual/nix/latest/advanced-topics/eval-profiler.html).
