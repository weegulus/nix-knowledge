+++
name = "nix-man-protocols-binary-cache-nix-cache-info-format"
description = "nix 2.35.6+jobserver (live) manual, protocols/binary-cache/nix-cache-info.md: Format -- Line-based key-value format:"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/protocols/binary-cache/nix-cache-info.md`
url: https://nix.dev/manual/nix/latest/protocols/binary-cache/nix-cache-info.html

## Format

Line-based key-value format:

```
Key: value
```

Leading and trailing whitespace is trimmed from values.
Lines without a colon are ignored.
Unknown keys are silently ignored.
