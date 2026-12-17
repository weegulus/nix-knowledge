---
source: cairns/nix-man-protocols-store-path.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-protocols-store-path

> nix 2.35.6+jobserver (live) manual, protocols/store-path.md: Complete Store Path Calculation -- This is the complete specification for how [store path]s are calculated.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/protocols/store-path.md`
url: https://nix.dev/manual/nix/latest/protocols/store-path.html

# Complete Store Path Calculation

This is the complete specification for how [store path]s are calculated.

The format of this specification is close to [Extended Backus–Naur form](https://en.wikipedia.org/wiki/Extended_Backus%E2%80%93Naur_form), but must deviate for a few things such as hash functions which we treat as bidirectional for specification purposes.

Regular users do *not* need to know this information --- store paths can be treated as black boxes computed from the properties of the store objects they refer to.
But for those interested in exactly how Nix works, e.g. if they are reimplementing it, this information can be useful.

[store path]: https://nix.dev/manual/nix/latest/store/store-path.html

## Related cairns

- [[nix-reference]]
