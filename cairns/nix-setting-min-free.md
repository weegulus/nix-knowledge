+++
name = "nix-setting-min-free"
description = "nix.conf setting min-free -- When free disk space in `/nix/store` drops below `min-free` during a build, Nix performs a garbage-collection until `max-free` bytes are available or there is no more garbage."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-min-free"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: min-free

`min-free = ...` in nix.conf, `--min-free` / `--option min-free ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `0` |  |
| nix 2.36.0 | yes | `0` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `0` |  |
| lix 2.95.4 | yes | `0` |  |
| lix 2.96.0 | yes | `0` |  |
| manix 2.37.0pre-5cc4538 | yes | `0` |  |
| nixdram 2.36.0-4 | yes | `0` |  |
| nixsuper 2.35.0pre-b327961 | yes | `0` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

When free disk space in `/nix/store` drops below `min-free` during a
build, Nix performs a garbage-collection until `max-free` bytes are
available or there is no more garbage. A value of `0` (the default)
disables this feature.

## doc (lix 2.95.4, lix 2.96.0)

When free disk space in `/nix/store` drops below `min-free` during a
build, Lix performs a garbage-collection until `max-free` bytes are
available or there is no more garbage. A value of `0` (the default)
disables this feature.
