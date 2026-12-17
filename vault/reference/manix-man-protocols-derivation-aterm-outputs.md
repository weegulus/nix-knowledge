---
source: cairns/manix-man-protocols-derivation-aterm-outputs.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-protocols-derivation-aterm-outputs

> manix 2.37.0pre-5cc4538 manual, protocols/derivation-aterm.md: Outputs -- Which sort of output is meant is not tagged; it is inferred from which of the three fields are empty.

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/protocols/derivation-aterm.md`

### Outputs

Which sort of output is meant is not tagged; it is inferred from which of the three fields are empty.

| `output-path` | `hash-algo` | `hash` | output |
| --- | --- | --- | --- |
| set | empty | empty | [input-addressed](https://nix.dev/manual/nix/latest/store/derivation/outputs/input-address.html) |
| empty | empty | empty | [deferred input-addressed](https://nix.dev/manual/nix/latest/store/derivation/outputs/input-address.html#deferred) |
| set | set | set | [fixed-output content-addressed](https://nix.dev/manual/nix/latest/store/derivation/outputs/content-address.html#fixed) |
| empty | set | empty | [floating content-addressed](https://nix.dev/manual/nix/latest/store/derivation/outputs/content-address.html#floating) |
| empty | set | `"impure"` | [impure][xp-feature-impure-derivations] |

A deferred output does not use a kind of addressing of its own: it is input-addressed, but its path is not yet known, which happens downstream of a floating content-addressed input.
Nothing gates it.
Floating outputs require [`ca-derivations`][xp-feature-ca-derivations] and impure ones [`impure-derivations`][xp-feature-impure-derivations]; a fixed-output one additionally requires [`dynamic-derivations`][xp-feature-dynamic-derivations] if its method is `text:`.

The `method-prefix` of `hash-algo` is the [content addressing method](https://nix.dev/manual/nix/latest/store/store-object/content-address.html):

| prefix | method |
| --- | --- |
| *(none)* | [Flat](https://nix.dev/manual/nix/latest/store/store-object/content-address.html#method-flat) |
| `r:` | [Nix Archive](https://nix.dev/manual/nix/latest/store/store-object/content-address.html#method-nix-archive) |
| `text:` | [Text](https://nix.dev/manual/nix/latest/store/store-object/content-address.html#method-text) |
| `git:` | [Git](https://nix.dev/manual/nix/latest/store/store-object/content-address.html#method-git) |

`hash` is lowercase, and carries no algorithm prefix of its own — the algorithm is named by `hash-algo`.

For a fixed-output derivation the `output-path` is redundant — it is a function of the content address — but it must still agree with it.
Two derivations that mean the same thing would otherwise have different encodings, and so different store paths.

## Related cairns

- [[nix-reference]]
