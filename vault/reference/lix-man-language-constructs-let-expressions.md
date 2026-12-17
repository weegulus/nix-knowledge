---
source: cairns/lix-man-language-constructs-let-expressions.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-language-constructs-let-expressions

> lix 2.96.0 manual, language/constructs.md: Let-expressions -- A let-expression allows you to define local variables for an expression.

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/language/constructs.md`

## Let-expressions

A let-expression allows you to define local variables for an expression.

> *let-in* = `let` [ *identifier* = *expr* ]... `in` *expr*

Example:

```nix
let
  x = "foo";
  y = "bar";
in x + y
```

This evaluates to `"foobar"`.

## Related cairns

- [[nix-reference]]
