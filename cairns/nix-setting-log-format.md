+++
name = "nix-setting-log-format"
description = "nix.conf setting log-format -- Set the format of log output; one of `raw`, `internal-json`, `bar`, `bar-with-logs`, `multiline` or `multiline-with-logs`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-log-format"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: log-format

`log-format = ...` in nix.conf, `--log-format` / `--option log-format ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | yes | `"auto"` |  |
| lix 2.96.0 | yes | `"auto"` |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (lix 2.95.4, lix 2.96.0)

Set the format of log output; one of `raw`, `internal-json`, `bar`, `bar-with-logs`, `multiline` or `multiline-with-logs`.

For legacy reasons, the default value "auto" makes the actual log format depend on which command you're using.
The legacy `nix-` CLI will use `raw-with-logs` (or `raw` with `-Q`/`--no-build-output`), and `nix3` commands will use `bar-with-logs`.
