+++
name = "lix-man-advanced-topics-distributed-builds-format-detection"
description = "lix 2.96.0 manual, advanced-topics/distributed-builds.md: Format detection -- At first, the given configuration is being parsed syntactically as a toml."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/advanced-topics/distributed-builds.md`

### Format detection

At first, the given configuration is being parsed syntactically as a toml.
If parsing fails and the given configuration contains a `"` the error is presented to the user, as those characters are necessary for TOML, but disallowed for the legacy format.
Otherwise, parsing is retried using the legacy format.
If non-syntactic errors are detected within the toml, the exception will always be shown to the user directly.
