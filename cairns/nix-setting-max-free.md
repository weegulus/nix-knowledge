+++
name = "nix-setting-max-free"
description = "nix.conf setting max-free -- When a garbage collection is triggered by the `min-free` option, it stops as soon as `max-free` bytes are available."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-max-free"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: max-free

`max-free = ...` in nix.conf, `--max-free` / `--option max-free ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `9223372036854775807` |  |
| nix 2.36.0 | yes | `9223372036854775807` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `9223372036854775807` |  |
| lix 2.95.4 | yes | `9223372036854775807` |  |
| lix 2.96.0 | yes | `9223372036854775807` |  |
| manix 2.37.0pre-5cc4538 | yes | `9223372036854775807` |  |
| nixdram 2.36.0-4 | yes | `9223372036854775807` |  |
| nixsuper 2.35.0pre-b327961 | yes | `9223372036854775807` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

When a garbage collection is triggered by the `min-free` option, it
stops as soon as `max-free` bytes are available. The default is
infinity (i.e. delete all garbage).
