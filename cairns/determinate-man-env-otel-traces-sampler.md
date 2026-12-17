+++
name = "determinate-man-env-otel-traces-sampler"
description = "determinate 3.24.5-main.59ec5e4 environment variable OTEL_TRACES_SAMPLER -- Selects the sampler used to decide which traces are recorded."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "env-otel-traces-sampler"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# env: OTEL_TRACES_SAMPLER

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/command-ref/env-common.md`

- <span id="env-OTEL_TRACES_SAMPLER">[`OTEL_TRACES_SAMPLER`](#env-OTEL_TRACES_SAMPLER)</span>

  Selects the [sampler](https://opentelemetry.io/docs/languages/sdk-configuration/general/#otel_traces_sampler) used to decide which traces are recorded.
  One of `always_on`, `always_off`, `traceidratio`, `parentbased_always_on` (the default), `parentbased_always_off` or `parentbased_traceidratio`.
  The `parentbased_*` samplers follow the sampling decision of the parent span, which propagates in the W3C trace context — so the Nix daemon and binary cache servers follow the client's decision, keeping traces complete or absent as a whole.
