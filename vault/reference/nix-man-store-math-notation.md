---
source: cairns/nix-man-store-math-notation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-math-notation

> nix 2.35.6+jobserver (live) manual, store/math-notation.md: Appendix: Math notation -- A few times in this manual, formal "proof trees" are used for natural deduction-style definition of various relations).

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/math-notation.md`
url: https://nix.dev/manual/nix/latest/store/math-notation.html

# Appendix: Math notation

A few times in this manual, formal "proof trees" are used for [natural deduction](https://en.wikipedia.org/wiki/Natural_deduction)-style definition of various [relations](https://en.wikipedia.org/wiki/Relation_(mathematics)).

The following grammar and assignment of metavariables to syntactic categories is used in these sections.

\\begin{align}
s, t &\in \text{store-path} \\\\
o &\in \text{output-name} \\\\
i, p &\in \text{deriving-path} \\\\
d &\in \text{derivation}
\\end{align}

\\begin{align}
\text{deriving-path} \quad p &::= s \mid (p, o)
\\end{align}

## Related cairns

- [[nix-reference]]
