---
source: cairns/nix-man-language-operators-update.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-operators-update

> nix 2.35.6+jobserver (live) manual, language/operators.md: Update -- Syntax *attrset1* // *attrset2* Update [attribute set] *attrset1* with names and values from *attrset2*.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/operators.md`
url: https://nix.dev/manual/nix/latest/language/operators.html

## Update

> **Syntax**
>
> *attrset1* // *attrset2*

Update [attribute set] *attrset1* with names and values from *attrset2*.

The returned attribute set will have all of the attributes in *attrset1* and *attrset2*.
If an attribute name is present in both, the attribute value from the latter is taken.

This operator is [strict](https://nix.dev/manual/nix/latest/language/evaluation.html#strictness) in both *attrset1* and *attrset2*.
That means that both arguments are evaluated to [weak head normal form](https://nix.dev/manual/nix/latest/language/evaluation.html#values), so the attribute sets themselves are evaluated, but their attribute values are not evaluated.

[Update]: #update

## Related cairns

- [[nix-reference]]
