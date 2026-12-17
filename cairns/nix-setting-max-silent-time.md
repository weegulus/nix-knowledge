+++
name = "nix-setting-max-silent-time"
description = "nix.conf setting max-silent-time -- This option defines the maximum number of seconds that a builder can go without producing any data on standard output or standard error."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-max-silent-time", "build-max-silent-time"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: max-silent-time

`max-silent-time = ...` in nix.conf, `--max-silent-time` / `--option max-silent-time ...` on the command line.

aliases: `build-max-silent-time`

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

This option defines the maximum number of seconds that a builder can
go without producing any data on standard output or standard error.
This is useful (for instance in an automated build system) to catch
builds that are stuck in an infinite loop, or to catch remote builds
that are hanging due to network problems. It can be overridden using
the `--max-silent-time` command line switch.

The value `0` means that there is no timeout. This is also the
default.
