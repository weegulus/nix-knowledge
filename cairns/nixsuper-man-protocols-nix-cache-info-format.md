+++
name = "nixsuper-man-protocols-nix-cache-info-format"
description = "nixsuper 2.35.0pre-b327961 manual, protocols/nix-cache-info.md: Format -- Line-based key-value format:"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/qxln0kp6mi6v66958ipwdc9fcf47h8n7-source/doc/manual/source/protocols/nix-cache-info.md`

## Format

Line-based key-value format:

```
Key: value
```

Leading and trailing whitespace is trimmed from values.
Lines without a colon are ignored.
Unknown keys are silently ignored.
