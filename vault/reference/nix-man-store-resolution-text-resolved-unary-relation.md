---
source: cairns/nix-man-store-resolution-text-resolved-unary-relation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-resolution-text-resolved-unary-relation

> nix 2.35.6+jobserver (live) manual, store/resolution.md: \\(\text{resolved}\\) unary relation -- \\[ \\begin{prooftree} \\AxiomC{$s \in \text{store-path}$} \\UnaryInfC{$s$ resolved} \\end{prooftree} \\] \\[ \\begin{prooftree} \\AxiomC{$\forall i \in \mat...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/resolution.md`
url: https://nix.dev/manual/nix/latest/store/resolution.html

### \\(\text{resolved}\\) unary relation

\\[
\\begin{prooftree}
\\AxiomC{$s \in \text{store-path}$}
\\UnaryInfC{$s$ resolved}
\\end{prooftree}
\\]

\\[
\\begin{prooftree}
\\AxiomC{$\forall i \in \mathrm{inputs}(d). i \text{ resolved}$}
\\UnaryInfC{$d$ resolved}
\\end{prooftree}
\\]

## Related cairns

- [[nix-reference]]
