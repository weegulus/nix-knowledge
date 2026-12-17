+++
name = "nix-setting-json-log-path"
description = "nix.conf setting json-log-path -- A file or unix socket to which JSON records of Nix's log output are written, in the same format as `--log-format internal-json` (without the `@nix ` prefixes on each line)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-json-log-path"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: json-log-path

`json-log-path = ...` in nix.conf, `--json-log-path` / `--option json-log-path ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `null` |  |
| nix 2.36.0 | yes | `null` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `null` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `null` |  |
| nixdram 2.36.0-4 | yes | `null` |  |
| nixsuper 2.35.0pre-b327961 | yes | `null` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

A file or unix socket to which JSON records of Nix's log output are
written, in the same format as `--log-format internal-json`
(without the `@nix ` prefixes on each line).
Concurrent writes to the same file by multiple Nix processes are not supported and
may result in interleaved or corrupted log records.

## doc (determinate 3.24.5-main.59ec5e4)

A file or Unix domain socket to which JSON records of Nix's log output are
written, in the same format as `--log-format internal-json`
(without the `@nix ` prefixes on each line).
Concurrent writes to the same file by multiple Nix processes are not supported and
may result in interleaved or corrupted log records.
