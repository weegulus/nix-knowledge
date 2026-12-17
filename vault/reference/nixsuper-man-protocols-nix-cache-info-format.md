---
source: cairns/nixsuper-man-protocols-nix-cache-info-format.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixsuper-man-protocols-nix-cache-info-format

> nixsuper 2.35.0pre-b327961 manual, protocols/nix-cache-info.md: Format -- Line-based key-value format:

source: `/nix/store/qxln0kp6mi6v66958ipwdc9fcf47h8n7-source/doc/manual/source/protocols/nix-cache-info.md`

## Format

Line-based key-value format:

```
Key: value
```

Leading and trailing whitespace is trimmed from values.
Lines without a colon are ignored.
Unknown keys are silently ignored.

## Related cairns

- [[nix-reference]]
