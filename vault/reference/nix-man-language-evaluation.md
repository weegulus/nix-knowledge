---
source: cairns/nix-man-language-evaluation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-evaluation

> nix 2.35.6+jobserver (live) manual, language/evaluation.md: Evaluation -- Evaluation is the process of turning a Nix expression into a Nix value.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/evaluation.md`
url: https://nix.dev/manual/nix/latest/language/evaluation.html

# Evaluation

Evaluation is the process of turning a Nix expression into a [Nix value](types.md).

This happens by a number of rules, such as:
- Constructing values from literals. 
  For example the number literal `1` is turned into the number value `1`.
- Applying operators
  For example the addition operator `+` is applied to two number values to produce a new number value.
- Applying built-in functions
  For example the expression `builtins.isInt 1` is evaluated to `true`.
- Applying user-defined functions
  For example the expression `(x: x + 1) 10` can[*](#laziness) be thought of rewriting `x` in the function body to the argument, `10 + 1`, which is then evaluated to `11`.

These rules are applied as needed, driven by the specific use of the expression. For example, this can occur in the Nix command line interface or interactively with the [repl (read-eval-print loop)](https://nix.dev/manual/nix/latest/command-ref/new-cli/nix3-repl.html), which is a useful tool when learning about evaluation.

## Related cairns

- [[nix-reference]]
