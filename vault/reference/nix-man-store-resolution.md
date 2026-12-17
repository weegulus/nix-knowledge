---
source: cairns/nix-man-store-resolution.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-resolution

> nix 2.35.6+jobserver (live) manual, store/resolution.md: Derivation Resolution -- *See this chapter's appendix on grammar and metavariable conventions.* To *resolve* a derivation is to replace its [inputs] with the simplest inputs &mdash;...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/resolution.md`
url: https://nix.dev/manual/nix/latest/store/resolution.html

# Derivation Resolution

*See [this chapter's appendix](https://nix.dev/manual/nix/latest/store/math-notation.html) on grammar and metavariable conventions.*

To *resolve* a derivation is to replace its [inputs] with the simplest inputs &mdash; plain store paths &mdash; that denote the same store objects.

Derivations that only have store paths as inputs are likewise called *resolved derivations*.
(They are called that whether they are in fact the output of derivation resolution, or just made that way without non-store-path inputs to begin with.)

## Related cairns

- [[nix-reference]]
