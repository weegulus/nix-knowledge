+++
name = "nix-setting-temp-dir"
description = "nix.conf setting temp-dir -- The directory on the host used as the default temporary directory."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-temp-dir"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: temp-dir

`temp-dir = ...` in nix.conf, `--temp-dir` / `--option temp-dir ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | yes | `null` |  |
| lix 2.96.0 | yes | `null` |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (lix 2.95.4, lix 2.96.0)

The directory on the host used as the default temporary directory.

If not set, Nix will use the system temporary directory indicated by the `TMPDIR` environment variable.

This will be used for anything that would otherwise fall back to `TMPDIR`, and the inherited `TMPDIR` value will be preserved for child processes to use.
If [`build-dir`](#conf-build-dir) is set, that takes precedence over this where it applies.

If set, the value must be a path that exists and is accessible to all users.
