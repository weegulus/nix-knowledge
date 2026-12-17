---
source: cairns/nix-man-language-operators-precedence-and-disjunctive-normal-form.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-operators-precedence-and-disjunctive-normal-form

> nix 2.35.6+jobserver (live) manual, language/operators.md: Precedence and disjunctive normal form -- The precedence of `&&` and `||` aligns with disjunctive normal form.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/operators.md`
url: https://nix.dev/manual/nix/latest/language/operators.html

### Precedence and disjunctive normal form

The precedence of `&&` and `||` aligns with disjunctive normal form.
Without parentheses, an expression describes multiple "permissible situations" (connected by `||`), where each situation consists of multiple simultaneous conditions (connected by `&&`).

For example, `A || B && C || D && E` is parsed as `A || (B && C) || (D && E)`, describing three permissible situations: A holds, or both B and C hold, or both D and E hold.

## Related cairns

- [[nix-reference]]
