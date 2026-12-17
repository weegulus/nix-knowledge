+++
name = "nix-setting-max-build-log-size"
description = "nix.conf setting max-build-log-size -- This option defines the maximum number of bytes that a builder can write to its stdout/stderr."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-max-build-log-size", "build-max-log-size"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: max-build-log-size

`max-build-log-size = ...` in nix.conf, `--max-build-log-size` / `--option max-build-log-size ...` on the command line.

aliases: `build-max-log-size`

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

This option defines the maximum number of bytes that a builder can
write to its stdout/stderr. If the builder exceeds this limit, it's
killed. A value of `0` (the default) means that there is no limit.

## doc (lix 2.95.4, lix 2.96.0)

This option defines the maximum number of bytes that a builder can
write to its stdout/stderr. If the builder exceeds this limit, it’s
killed. A value of `0` (the default) means that there is no limit.
