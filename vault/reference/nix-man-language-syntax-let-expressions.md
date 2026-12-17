---
source: cairns/nix-man-language-syntax-let-expressions.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-syntax-let-expressions

> nix 2.35.6+jobserver (live) manual, language/syntax.md: Let-expressions -- A let-expression allows you to define local variables for an expression.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/syntax.md`
url: https://nix.dev/manual/nix/latest/language/syntax.html

## Let-expressions

A let-expression allows you to define local variables for an expression.

> *let-in* = `let` [ *identifier* = *expr* `;` ]... `in` *expr*

Example:

```nix
let
  x = "foo";
  y = "bar";
in x + y
```

This evaluates to `"foobar"`.

There is also another, older, syntax for let expressions that should not be used in new code:

> *let* = `let` `{` *identifier* = *expr* `;` [ *identifier* = *expr* `;`]...  `}`

In this form, the attribute set between the `{` `}` is recursive.

One of the attributes must have the special name `body`,
which is the result of the expression.

Example:

```nix
let {
  foo = bar;
  bar = "baz";
  body = foo;
}
```

This evaluates to "baz".

## Related cairns

- [[nix-reference]]
