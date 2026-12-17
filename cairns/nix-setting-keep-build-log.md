+++
name = "nix-setting-keep-build-log"
description = "nix.conf setting keep-build-log -- If set to `true` (the default), Nix writes the build log of a derivation (i.e."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-keep-build-log", "build-keep-log"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: keep-build-log

`keep-build-log = ...` in nix.conf, `--keep-build-log` / `--option keep-build-log ...` on the command line.

aliases: `build-keep-log`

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

If set to `true` (the default), Nix writes the build log of a
derivation (i.e. the standard output and error of its builder) to
the directory `/nix/var/log/nix/drvs`. The build log can be
retrieved using the command `nix-store -l path`.

## doc (lix 2.95.4, lix 2.96.0)

If set to `true` (the default), Lix will write the build log of a
derivation (i.e. the standard output and error of its builder) to
the directory `/nix/var/log/nix/drvs`. The build log can be
retrieved using the command `nix-store -l path`.
