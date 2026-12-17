---
source: cairns/nix-man-language-operators-function-application.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-operators-function-application

> nix 2.35.6+jobserver (live) manual, language/operators.md: Function application -- Syntax *func* *expr* Apply the callable value *func* to the argument *expr*.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/operators.md`
url: https://nix.dev/manual/nix/latest/language/operators.html

## Function application

> **Syntax**
>
> *func* *expr*

Apply the callable value *func* to the argument *expr*. Note the absence of any visible operator symbol.
A callable value is either:
- a [user-defined function][function]
- a [built-in][builtins] function
- an attribute set with a [`__functor` attribute](./syntax.md#attr-__functor)

> **Warning**
>
> [List][list] items are also separated by whitespace, which means that function calls in list items must be enclosed by parentheses.

## Related cairns

- [[nix-reference]]
