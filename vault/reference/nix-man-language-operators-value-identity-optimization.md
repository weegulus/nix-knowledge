---
source: cairns/nix-man-language-operators-value-identity-optimization.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-operators-value-identity-optimization

> nix 2.35.6+jobserver (live) manual, language/operators.md: Value identity optimization -- Nix performs equality comparisons of nested values by pointer equality or more abstractly, _identity_.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/operators.md`
url: https://nix.dev/manual/nix/latest/language/operators.html

### Value identity optimization

Nix performs equality comparisons of nested values by pointer equality or more abstractly, _identity_.
Nix semantics ideally do not assign a unique identity to values as they are created, but equality is an exception to this rule.
The disputable benefit of this is that it is more efficient, and it allows cyclical structures to be compared, e.g. `let x = { x = x; }; in x == x` evaluates to `true`.
However, as a consequence, it makes a function equal to itself when the comparison is made in a list or attribute set, in contradiction to a simple direct comparison.

[function]: ./syntax.md#functions

[Equality]: #equality

## Related cairns

- [[nix-reference]]
