+++
name = "nix-setting-otlp-headers"
description = "nix.conf setting otlp-headers -- Extra HTTP headers to send to the collector, e.g."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-otlp-headers"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: otlp-headers

`otlp-headers = ...` in nix.conf, `--otlp-headers` / `--option otlp-headers ...` on the command line.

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

Extra HTTP headers to send to the collector, e.g. to pass an
authorization token.

This uses the same syntax as the `OTEL_EXPORTER_OTLP_HEADERS`
environment variable (which overrides it): a comma-separated list of
`name=value` pairs, where the values are percent-encoded. For
instance,

```
otlp-headers = authorization=Bearer%20secret123
```

sends the header `authorization: Bearer secret123`.
