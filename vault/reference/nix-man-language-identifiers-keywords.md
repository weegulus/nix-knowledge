---
source: cairns/nix-man-language-identifiers-keywords.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-identifiers-keywords

> nix 2.35.6+jobserver (live) manual, language/identifiers.md: Keywords -- These keywords are reserved and cannot be used as identifiers: - `assert` - [`else`][if] - [`if`][if] - [`in`][let] - `inherit` - [`let`][let] - `or` (see no...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/identifiers.md`
url: https://nix.dev/manual/nix/latest/language/identifiers.html

# Keywords

These keywords are reserved and cannot be used as [identifiers](#identifiers):

- [`assert`](./syntax.md#assertions)
- [`else`][if]
- [`if`][if]
- [`in`][let]
- [`inherit`](./syntax.md#inheriting-attributes)
- [`let`][let]
- [`or`](./operators.md#attribute-selection) (see note)
- [`rec`](./syntax.md#recursive-sets)
- [`then`][if]
- [`with`](./syntax.md#with-expressions)

[if]: ./syntax.md#conditionals
[let]: ./syntax.md#let-expressions

> **Note**
>
> The Nix language evaluator currently allows `or` to be used as a name in some contexts, for backwards compatibility reasons.
> Users are advised not to rely on this.
>
> There are long-standing issues with how `or` is parsed as a name, which can't be resolved without making a breaking change to the language.

## Related cairns

- [[nix-reference]]
