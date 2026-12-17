+++
name = "lix-man-contributing-deprecated-features-what-are-deprecated-features"
description = "lix 2.96.0 manual, contributing/deprecated-features.md: What are deprecated features? -- Deprecated features are disabled by default, with the intent to eventually remove them."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/contributing/deprecated-features.md`

# What are deprecated features?

Deprecated features are disabled by default, with the intent to eventually remove them.
Users must explicitly enable them to keep using them, by toggling the associated [deprecated feature flags](https://docs.lix.systems/manual/lix/stable/command-ref/conf-file.html#conf-deprecated-features).
This allows backwards compatibility and a graceful transition away from undesired features.
