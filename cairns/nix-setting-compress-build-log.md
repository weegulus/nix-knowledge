+++
name = "nix-setting-compress-build-log"
description = "nix.conf setting compress-build-log -- If set to `true` (the default), build logs written to `/nix/var/log/nix/drvs` are compressed on the fly using bzip2."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-compress-build-log", "build-compress-log"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: compress-build-log

`compress-build-log = ...` in nix.conf, `--compress-build-log` / `--option compress-build-log ...` on the command line.

aliases: `build-compress-log`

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

If set to `true` (the default), build logs written to
`/nix/var/log/nix/drvs` are compressed on the fly using bzip2.
Otherwise, they are not compressed.

## doc (lix 2.95.4, lix 2.96.0)

If set to `true` (the default), build logs written to
`/nix/var/log/nix/drvs` will be compressed on the fly using bzip2.
Otherwise, they will not be compressed.
