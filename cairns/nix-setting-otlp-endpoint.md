+++
name = "nix-setting-otlp-endpoint"
description = "nix.conf setting otlp-endpoint -- The base URL of the OpenTelemetry collector to which traces are sent, e.g."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-otlp-endpoint"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: otlp-endpoint

`otlp-endpoint = ...` in nix.conf, `--otlp-endpoint` / `--option otlp-endpoint ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | yes | `""` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (determinate 3.24.5-main.59ec5e4)

The base URL of the OpenTelemetry collector to which traces are sent,
e.g. `https://otel.example.org`. The path `/v1/traces` is appended
automatically.

Only used if `otlp` is enabled. Overridden by the
`OTEL_EXPORTER_OTLP_ENDPOINT` environment variable.
