+++
name = "determinate-man-env-otel-exporter-otlp-endpoint"
description = "determinate 3.24.5-main.59ec5e4 environment variable OTEL_EXPORTER_OTLP_ENDPOINT -- The base URL of the OpenTelemetry collector to which traces are sent, e.g."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "env-otel-exporter-otlp-endpoint"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# env: OTEL_EXPORTER_OTLP_ENDPOINT

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/command-ref/env-common.md`

- <span id="env-OTEL_EXPORTER_OTLP_ENDPOINT">[`OTEL_EXPORTER_OTLP_ENDPOINT`](#env-OTEL_EXPORTER_OTLP_ENDPOINT)</span>

  The base URL of the OpenTelemetry collector to which traces are sent, e.g. `https://otel.example.org`.
  The path `/v1/traces` is appended automatically.
  Note: the URL should *not* have a trailing slash, since the resulting double slash confuses some collectors.
  Overrides the [`otlp-endpoint`](@docroot@/command-ref/conf-file.md#conf-otlp-endpoint) setting.
