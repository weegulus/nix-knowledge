+++
name = "nix-cli-config-show"
description = "nix config show -- show the Nix configuration or the value of a specific setting"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-config-show"]
related = ["nix-reference", "nix-cli-config"]
status = "active"
verified = "2026-12-08"
+++

# nix config show

`nix config show [name]`

show the Nix configuration or the value of a specific setting

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes, needs `nix-command` |
| nix 2.36.0 | yes, needs `nix-command` |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes, needs `nix-command` |
| lix 2.96.0 | yes, needs `nix-command` |
| manix 2.37.0pre-5cc4538 | yes, needs `nix-command` |
| nixdram 2.36.0-4 | yes, needs `nix-command` |
| nixsuper 2.35.0pre-b327961 | yes, needs `nix-command` |

## aliases

- `nix show-config` (Deprecated, nix 2.35.6+jobserver (live))
- `nix show-config` (Deprecated, nix 2.36.0)
- `nix show-config` (Deprecated, determinate 3.24.5-main.59ec5e4)
- `nix show-config` (alias, lix 2.95.4)
- `nix show-config` (alias, lix 2.96.0)
- `nix show-config` (Deprecated, manix 2.37.0pre-5cc4538)
- `nix show-config` (Deprecated, nixsuper 2.35.0pre-b327961)

## flags

- `--json` : Produce output in JSON format, suitable for consumption by another program.
- `--no-pretty` : Print compact JSON output on a single line, even when the output is a terminal. Some commands may print multiple JSON objects on separate lines. See `--pretty`. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--pretty` : Print multi-line, indented JSON output for readability. Default: indent if output is to a terminal. This option is only effective when `--json` is also specified. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
