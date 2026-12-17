---
source: cairns/nix-man-language-operators-string-and-path-concatenation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-operators-string-and-path-concatenation

> nix 2.35.6+jobserver (live) manual, language/operators.md: String and path concatenation -- Syntax *string* + *path* Concatenate *[string]* with *[path]*.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/operators.md`
url: https://nix.dev/manual/nix/latest/language/operators.html

## String and path concatenation

> **Syntax**
>
> *string* + *path*

Concatenate *[string]* with *[path]*.
The result is a string.

> **Important**
>
> The file or directory at *path* must exist and is copied to the [store].
> The path appears in the result as the corresponding [store path].

[store path]: https://nix.dev/manual/nix/latest/store/store-path.html
[store]: https://nix.dev/manual/nix/latest/glossary.html#gloss-store

[String and path concatenation]: #string-and-path-concatenation

## Related cairns

- [[nix-reference]]
