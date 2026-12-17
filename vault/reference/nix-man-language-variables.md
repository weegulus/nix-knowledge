---
source: cairns/nix-man-language-variables.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-variables

> nix 2.35.6+jobserver (live) manual, language/variables.md: Variables -- A *variable* is an identifier used as an expression.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/variables.md`
url: https://nix.dev/manual/nix/latest/language/variables.html

# Variables

A *variable* is an [identifier](identifiers.md) used as an expression.

> **Syntax**
>
> *expression* → *identifier*

A variable must have the same name as a definition in the [scope](./scope.md) that encloses it.
The value of a variable is the value of the corresponding expression in the enclosing scope.

## Related cairns

- [[nix-reference]]
