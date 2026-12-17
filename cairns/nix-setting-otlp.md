+++
name = "nix-setting-otlp"
description = "nix.conf setting otlp -- Whether to export OpenTelemetry traces of Nix's activities (such as evaluation, builds, substitutions and HTTP requests)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-otlp"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: otlp

`otlp = ...` in nix.conf, `--otlp` / `--option otlp ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (determinate 3.24.5-main.59ec5e4)

Whether to export [OpenTelemetry](https://opentelemetry.io/) traces of
Nix's activities (such as evaluation, builds, substitutions and HTTP
requests). Requires `otlp-endpoint` to be set as well.

Setting the `OTEL_EXPORTER_OTLP_ENDPOINT` or
`OTEL_EXPORTER_OTLP_TRACES_ENDPOINT` environment variable enables
tracing regardless of this setting.
