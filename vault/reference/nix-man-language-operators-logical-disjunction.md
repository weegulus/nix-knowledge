---
source: cairns/nix-man-language-operators-logical-disjunction.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-operators-logical-disjunction

> nix 2.35.6+jobserver (live) manual, language/operators.md: Logical disjunction -- Syntax *bool1* `||` *bool2* Logical OR.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/operators.md`
url: https://nix.dev/manual/nix/latest/language/operators.html

## Logical disjunction

> **Syntax**
>
> *bool1* `||` *bool2*

Logical OR. Equivalent to `if` *bool1* `then true` `else` *bool2*.

This operator is [strict](https://nix.dev/manual/nix/latest/language/evaluation.html#strictness) in *bool1*, but only evaluates *bool2* if *bool1* is `false`.

> **Example**
>
> ```nix
> true || false
> => true
>
> true || throw "never evaluated"
> => true
> ```

[Logical disjunction]: #logical-disjunction

## Related cairns

- [[nix-reference]]
