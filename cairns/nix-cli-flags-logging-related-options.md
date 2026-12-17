+++
name = "nix-cli-flags-logging-related-options"
description = "nix CLI flags, Logging-related options: --debug, --log-format, --print-build-logs, --quiet, --verbose"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix CLI flag group: Logging-related options

5 flags.

- `--debug` : Set the logging verbosity level to 'debug'.
- `--log-format` *format*: Set the format of log output; one of `raw`, `internal-json`, `bar` or `bar-with-logs`. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--print-build-logs` / `-L`  (needs `nix-command`): Print full build logs on standard error.
- `--quiet` : Decrease the logging verbosity level.
- `--verbose` / `-v` : Increase the logging verbosity level.
