---
source: cairns/nix-man-language-string-interpolation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-string-interpolation

> nix 2.35.6+jobserver (live) manual, language/string-interpolation.md: String interpolation -- String interpolation is a language feature where a [string], [path], or [attribute name][attribute set] can contain expressions enclosed in `${ }` (dollar-si...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/string-interpolation.md`
url: https://nix.dev/manual/nix/latest/language/string-interpolation.html

# String interpolation

String interpolation is a language feature where a [string], [path], or [attribute name][attribute set] can contain expressions enclosed in `${ }` (dollar-sign with curly brackets).

Such a construct is called *interpolated string*, and the expression inside is an [interpolated expression](#interpolated-expression).

[string]: ./types.md#type-string
[path]: ./types.md#type-path
[attribute set]: ./types.md#type-attrs

> **Syntax**
>
> *interpolation_element* → `${` *expression* `}`

## Related cairns

- [[nix-reference]]
