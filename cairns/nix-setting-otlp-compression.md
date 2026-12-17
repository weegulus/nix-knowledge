+++
name = "nix-setting-otlp-compression"
description = "nix.conf setting otlp-compression -- The compression to apply to exported traces: `gzip` (the default) or `none`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-otlp-compression"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: otlp-compression

`otlp-compression = ...` in nix.conf, `--otlp-compression` / `--option otlp-compression ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | yes | `"gzip"` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (determinate 3.24.5-main.59ec5e4)

The compression to apply to exported traces: `gzip` (the default) or
`none`.

Overridden by the `OTEL_EXPORTER_OTLP_COMPRESSION` environment
variable.
