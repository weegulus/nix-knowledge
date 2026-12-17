---
source: cairns/nix-man-command-ref-nix-store-query-common-query-options.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-store-query-common-query-options

> nix 2.35.6+jobserver (live) manual, command-ref/nix-store/query.md: Common query options -- - `--use-output` / `-u` For each argument to the query that is a [store derivation], apply the query to the output path of the derivation instead.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/query.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/query.html

# Common query options

- `--use-output` / `-u`

  For each argument to the query that is a [store derivation], apply the
  query to the output path of the derivation instead.

- `--force-realise` / `-f`

  Realise each argument to the query first (see [`nix-store --realise`](./realise.md)).

[store derivation]: https://nix.dev/manual/nix/latest/glossary.html#gloss-store-derivation

## Related cairns

- [[nix-reference]]
