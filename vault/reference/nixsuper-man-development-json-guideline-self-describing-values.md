---
source: cairns/nixsuper-man-development-json-guideline-self-describing-values.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixsuper-man-development-json-guideline-self-describing-values

> nixsuper 2.35.0pre-b327961 manual, development/json-guideline.md: Self-describing values -- As described in the previous section, it's crucial that schemas can be extended with new fields without breaking compatibility.

source: `/nix/store/qxln0kp6mi6v66958ipwdc9fcf47h8n7-source/doc/manual/source/development/json-guideline.md`

## Self-describing values

As described in the previous section, it's crucial that schemas can be extended with new fields without breaking compatibility.
However, that should *not* mean we use the presence/absence of fields to indicate optional information *within* a version of the schema.
Instead, always include the field, and use `null` to indicate the "nothing" case.

## Related cairns

- [[nix-reference]]
