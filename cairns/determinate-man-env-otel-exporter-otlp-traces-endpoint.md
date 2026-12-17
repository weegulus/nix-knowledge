+++
name = "determinate-man-env-otel-exporter-otlp-traces-endpoint"
description = "determinate 3.24.5-main.59ec5e4 environment variable OTEL_EXPORTER_OTLP_TRACES_ENDPOINT -- The full URL to which traces are sent, used as-is (nothing is appended)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "env-otel-exporter-otlp-traces-endpoint"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# env: OTEL_EXPORTER_OTLP_TRACES_ENDPOINT

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/command-ref/env-common.md`

- <span id="env-OTEL_EXPORTER_OTLP_TRACES_ENDPOINT">[`OTEL_EXPORTER_OTLP_TRACES_ENDPOINT`](#env-OTEL_EXPORTER_OTLP_TRACES_ENDPOINT)</span>

  The full URL to which traces are sent, used as-is (nothing is appended).
  Takes precedence over `OTEL_EXPORTER_OTLP_ENDPOINT`.

- Other standard [OTLP exporter variables](https://opentelemetry.io/docs/languages/sdk-configuration/otlp-exporter/) are also honored, such as `OTEL_EXPORTER_OTLP_HEADERS` (e.g. to pass an authorization header) and `OTEL_EXPORTER_OTLP_COMPRESSION` (set to `gzip` to compress uploads).
  These override the [`otlp-headers`](@docroot@/command-ref/conf-file.md#conf-otlp-headers) and [`otlp-compression`](@docroot@/command-ref/conf-file.md#conf-otlp-compression) settings respectively, and use the same syntax.
