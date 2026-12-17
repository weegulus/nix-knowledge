---
source: cairns/determinate-man-command-ref-env-common-opentelemetry-tracing-environment-variables.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-command-ref-env-common-opentelemetry-tracing-environment-variables

> determinate 3.24.5-main.59ec5e4 manual, command-ref/env-common.md: OpenTelemetry tracing environment variables -- Nix can emit OpenTelemetry traces of its activities (such as evaluation, builds, substitutions and HTTP requests), exported using the OTLP/HTTP protocol.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/command-ref/env-common.md`

## OpenTelemetry tracing environment variables

Nix can emit [OpenTelemetry](https://opentelemetry.io/) traces of its activities (such as evaluation, builds, substitutions and HTTP requests), exported using the OTLP/HTTP protocol.
Tracing is a no-op unless one of the endpoint variables below is set, or the [`otlp`](@docroot@/command-ref/conf-file.md#conf-otlp) and [`otlp-endpoint`](@docroot@/command-ref/conf-file.md#conf-otlp-endpoint) settings are configured.
The variables below take precedence over the corresponding settings; in particular, setting an endpoint variable enables tracing even if `otlp` is disabled.
When talking to the Nix daemon (including a remote one via `ssh-ng://`) or to a binary cache server, Nix propagates the [W3C trace context](https://www.w3.org/TR/trace-context/), so that work done on your behalf by other processes or servers shows up in the same trace.
Note that a daemon exports its own spans, so it needs its own OTLP configuration; in particular, environment variables aren't inherited over SSH, so a remote daemon has to be configured through the remote machine's `nix.conf`.

- <span id="env-OTEL_EXPORTER_OTLP_ENDPOINT">[`OTEL_EXPORTER_OTLP_ENDPOINT`](#env-OTEL_EXPORTER_OTLP_ENDPOINT)</span>

  The base URL of the OpenTelemetry collector to which traces are sent, e.g. `https://otel.example.org`.
  The path `/v1/traces` is appended automatically.
  Note: the URL should *not* have a trailing slash, since the resulting double slash confuses some collectors.
  Overrides the [`otlp-endpoint`](@docroot@/command-ref/conf-file.md#conf-otlp-endpoint) setting.

- <span id="env-OTEL_EXPORTER_OTLP_TRACES_ENDPOINT">[`OTEL_EXPORTER_OTLP_TRACES_ENDPOINT`](#env-OTEL_EXPORTER_OTLP_TRACES_ENDPOINT)</span>

  The full URL to which traces are sent, used as-is (nothing is appended).
  Takes precedence over `OTEL_EXPORTER_OTLP_ENDPOINT`.

- Other standard [OTLP exporter variables](https://opentelemetry.io/docs/languages/sdk-configuration/otlp-exporter/) are also honored, such as `OTEL_EXPORTER_OTLP_HEADERS` (e.g. to pass an authorization header) and `OTEL_EXPORTER_OTLP_COMPRESSION` (set to `gzip` to compress uploads).
  These override the [`otlp-headers`](@docroot@/command-ref/conf-file.md#conf-otlp-headers) and [`otlp-compression`](@docroot@/command-ref/conf-file.md#conf-otlp-compression) settings respectively, and use the same syntax.

- <span id="env-OTEL_TRACES_SAMPLER">[`OTEL_TRACES_SAMPLER`](#env-OTEL_TRACES_SAMPLER)</span>

  Selects the [sampler](https://opentelemetry.io/docs/languages/sdk-configuration/general/#otel_traces_sampler) used to decide which traces are recorded.
  One of `always_on`, `always_off`, `traceidratio`, `parentbased_always_on` (the default), `parentbased_always_off` or `parentbased_traceidratio`.
  The `parentbased_*` samplers follow the sampling decision of the parent span, which propagates in the W3C trace context — so the Nix daemon and binary cache servers follow the client's decision, keeping traces complete or absent as a whole.

- <span id="env-OTEL_TRACES_SAMPLER_ARG">[`OTEL_TRACES_SAMPLER_ARG`](#env-OTEL_TRACES_SAMPLER_ARG)</span>

  For the `traceidratio` samplers: the fraction of traces to record, e.g. `0.01`. Defaults to `1.0`.

## Related cairns

- [[nix-reference]]
