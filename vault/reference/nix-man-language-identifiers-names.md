---
source: cairns/nix-man-language-identifiers-names.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-identifiers-names

> nix 2.35.6+jobserver (live) manual, language/identifiers.md: Names -- A *name* can be written as an identifier or a string literal.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/identifiers.md`
url: https://nix.dev/manual/nix/latest/language/identifiers.html

# Names

A *name* can be written as an [identifier](#identifiers) or a [string literal](./string-literals.md).

> **Syntax**
>
> *name* → *identifier* | *string*

Names are used in [attribute sets](./syntax.md#attrs-literal), [`let` bindings](./syntax.md#let-expressions), and [`inherit`](./syntax.md#inheriting-attributes).
Two names are the same if they represent the same sequence of characters, regardless of whether they are written as identifiers or strings.

## Related cairns

- [[nix-reference]]
