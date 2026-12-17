---
source: cairns/manix-man-protocols-derivation-aterm-input-derivations.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-protocols-derivation-aterm-input-derivations

> manix 2.37.0pre-5cc4538 manual, protocols/derivation-aterm.md: Input derivations -- Each entry pairs the store path of an input derivation with the outputs of it that are used:

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/protocols/derivation-aterm.md`

### Input derivations

Each entry pairs the store path of an input derivation with the outputs of it that are used:

```ebnf
input-drv-node = output-names ;
output-names   = "[" [ output-name { "," output-name } ] "]" ;
```

In the `DrvWithVersion("xp-dyn-drv", ...)` form
— which requires the [`dynamic-derivations`][xp-feature-dynamic-derivations] experimental feature —
a node may instead nest, to name an output of a derivation that is *itself* an output of a derivation:

```ebnf
input-drv-node = output-names
               | "(" output-names "," "[" [ child { "," child } ] "]" ")" ;
child          = "(" output-name "," input-drv-node ")" ;
```

## Related cairns

- [[nix-reference]]
