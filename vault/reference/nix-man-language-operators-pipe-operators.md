---
source: cairns/nix-man-language-operators-pipe-operators.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-operators-pipe-operators

> nix 2.35.6+jobserver (live) manual, language/operators.md: Pipe operators -- - *a* `|>` *b* is equivalent to *b* *a* - *a* `<|` *b* is equivalent to *a* *b* Example

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/operators.md`
url: https://nix.dev/manual/nix/latest/language/operators.html

## Pipe operators

- *a* `|>` *b* is equivalent to *b* *a*
- *a* `<|` *b* is equivalent to *a* *b*

> **Example**
>
> ```
> nix-repl> 1 |> builtins.add 2 |> builtins.mul 3
> 9
>
> nix-repl> builtins.add 1 <| builtins.mul 2 <| 3
> 7
> ```

> **Warning**
>
> This syntax is part of an
> [experimental feature](https://nix.dev/manual/nix/latest/development/experimental-features.html)
> and may change in future releases.
>
> To use this syntax, make sure the
> [`pipe-operators` experimental feature](https://nix.dev/manual/nix/latest/development/experimental-features.html#xp-feature-pipe-operators)
> is enabled.
> For example, include the following in [`nix.conf`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html):
>
> ```
> extra-experimental-features = pipe-operators
> ```

[Pipe operator]: #pipe-operators
[builtins]: ./builtins.md
[Function application]: #function-application

## Related cairns

- [[nix-reference]]
