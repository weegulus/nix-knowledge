+++
name = "nix-setting-enable-core-dumps"
description = "nix.conf setting enable-core-dumps -- If set to `false` (the default), `RLIMIT_CORE` has a soft limit of zero."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-enable-core-dumps"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: enable-core-dumps

`enable-core-dumps = ...` in nix.conf, `--enable-core-dumps` / `--option enable-core-dumps ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | yes | `false` |  |
| lix 2.96.0 | yes | `false` |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (lix 2.95.4, lix 2.96.0)

If set to `false` (the default), `RLIMIT_CORE` has a soft limit of zero.
If set to `true`, the soft limit is infinite.

The hard limit is always infinite.
