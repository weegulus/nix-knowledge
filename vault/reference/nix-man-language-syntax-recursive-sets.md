---
source: cairns/nix-man-language-syntax-recursive-sets.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-syntax-recursive-sets

> nix 2.35.6+jobserver (live) manual, language/syntax.md: Recursive sets -- Recursive sets are like normal attribute sets, but the attributes can refer to each other.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/syntax.md`
url: https://nix.dev/manual/nix/latest/language/syntax.html

## Recursive sets

Recursive sets are like normal [attribute sets](./types.md#type-attrs), but the attributes can refer to each other.

> *rec-attrset* = `rec {` [ *name* `=` *expr* `;` `]`... `}`

Example:

```nix
rec {
  x = y;
  y = 123;
}.x
```

This evaluates to `123`.

Note that without `rec` the binding `x = y;` would
refer to the variable `y` in the surrounding scope, if one exists, and
would be invalid if no such variable exists. That is, in a normal
(non-recursive) set, attributes are not added to the lexical scope; in a
recursive set, they are.

Recursive sets of course introduce the danger of infinite recursion. For
example, the expression

```nix
rec {
  x = y;
  y = x;
}.x
```

will crash with an `infinite recursion encountered` error message.

## Related cairns

- [[nix-reference]]
