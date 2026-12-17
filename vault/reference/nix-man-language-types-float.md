---
source: cairns/nix-man-language-types-float.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-types-float

> nix 2.35.6+jobserver (live) manual, language/types.md: Float -- A _float_ in the Nix language is a 64-bit IEEE 754 floating-point number.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/types.md`
url: https://nix.dev/manual/nix/latest/language/types.html#type-float

### Float {#type-float}

A _float_ in the Nix language is a 64-bit [IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) floating-point number.

Most non-negative floats can be expressed as [float literals](syntax.md#number-literal).
Negative floats are created with the [arithmetic negation operator](./operators.md#arithmetic).
The function [`builtins.isFloat`](builtins.md#builtins-isFloat) can be used to determine if a value is a float.

## Related cairns

- [[nix-reference]]
