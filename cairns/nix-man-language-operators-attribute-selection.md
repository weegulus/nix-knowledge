+++
name = "nix-man-language-operators-attribute-selection"
description = "nix 2.35.6+jobserver (live) manual, language/operators.md: Attribute selection -- Syntax *attrset* `.` *attrpath* \\[ `or` *expr* \\] Select the attribute denoted by attribute path *attrpath* from [attribute set] *attrset*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/operators.md`
url: https://nix.dev/manual/nix/latest/language/operators.html

## Attribute selection

> **Syntax**
>
> *attrset* `.` *attrpath* \[ `or` *expr* \]

Select the attribute denoted by attribute path *attrpath* from [attribute set] *attrset*.
If the attribute doesn’t exist, return the *expr* after `or` if provided, otherwise abort evaluation.

[Attribute selection]: #attribute-selection
