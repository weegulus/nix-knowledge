---
source: cairns/nix-man-command-ref-nix-instantiate-description.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-instantiate-description

> nix 2.35.6+jobserver (live) manual, command-ref/nix-instantiate.md: Description -- The command `nix-instantiate` produces [store derivation]s from (high-level) Nix expressions.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-instantiate.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-instantiate.html

# Description

The command `nix-instantiate` produces [store derivation]s from (high-level) Nix expressions.
It evaluates the Nix expressions in each of *files* (which defaults to
*./default.nix*). Each top-level expression should evaluate to a
derivation, a list of derivations, or a set of derivations. The paths
of the resulting store derivations are printed on standard output.

[store derivation]: https://nix.dev/manual/nix/latest/glossary.html#gloss-store-derivation

If *files* is the character `-`, then a Nix expression will be read from
standard input.

## Related cairns

- [[nix-reference]]
