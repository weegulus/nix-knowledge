---
source: cairns/nix-man-language-types-boolean.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-types-boolean

> nix 2.35.6+jobserver (live) manual, language/types.md: Boolean -- A _boolean_ in the Nix language is one of _true_ or _false_.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/types.md`
url: https://nix.dev/manual/nix/latest/language/types.html#type-bool

### Boolean {#type-bool}

A _boolean_ in the Nix language is one of _true_ or _false_.

<!-- TODO: mention the top-level environment -->

These values are available as attributes of [`builtins`](builtins.md#builtins-builtins) as [`builtins.true`](builtins.md#builtins-true) and [`builtins.false`](builtins.md#builtins-false).
The function [`builtins.isBool`](builtins.md#builtins-isBool) can be used to determine if a value is a boolean.

## Related cairns

- [[nix-reference]]
