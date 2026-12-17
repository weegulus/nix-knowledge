+++
name = "nix-man-language-operators-logical-implication"
description = "nix 2.35.6+jobserver (live) manual, language/operators.md: Logical implication -- Syntax *bool1* `->` *bool2* Logical implication."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/operators.md`
url: https://nix.dev/manual/nix/latest/language/operators.html

## Logical implication

> **Syntax**
>
> *bool1* `->` *bool2*

Logical implication. Equivalent to `!`*bool1* `||` *bool2* (or `if` *bool1* `then` *bool2* `else true`).

This operator is [strict](https://nix.dev/manual/nix/latest/language/evaluation.html#strictness) in *bool1*, but only evaluates *bool2* if *bool1* is `true`.

> **Example**
>
> ```nix
> true -> false
> => false
>
> false -> throw "never evaluated"
> => true
> ```

[Logical implication]: #logical-implication
