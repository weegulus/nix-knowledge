---
source: cairns/nix-man-development-data-modeling-self-describing-values.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-data-modeling-self-describing-values

> nix 2.35.6+jobserver (live) manual, development/data-modeling.md: Self-describing values -- As described in the previous section, it's crucial that schemas can be extended with new fields without breaking compatibility.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/data-modeling.md`
url: https://nix.dev/manual/nix/latest/development/data-modeling.html

## Self-describing values

As described in the previous section, it's crucial that schemas can be extended with new fields without breaking compatibility.
However, that should *not* mean we use the presence/absence of fields to indicate optional information *within* a version of the schema.
Instead, always include the field, and use `null` to indicate the "nothing" case.

## Related cairns

- [[nix-reference]]
