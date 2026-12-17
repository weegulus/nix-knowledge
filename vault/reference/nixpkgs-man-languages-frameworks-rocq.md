---
source: cairns/nixpkgs-man-languages-frameworks-rocq.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-rocq

> nixpkgs manual, languages-frameworks/rocq.section.md: Rocq and rocq packages -- Note that "The Rocq Prover" (Rocq for short) is the new name of the proof assistant formerly known as Coq.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/rocq.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-language-rocq

# Rocq and rocq packages {#sec-language-rocq}

Note that "The Rocq Prover" (Rocq for short) is the new name of the
proof assistant formerly known as Coq. The `coq` and `coqPackages`
derivations currently remain for both older versions of Coq, but also
as compatibility aliases for some versions of Rocq. In both cases, the
`coq` and `rocq-core` attributes exist. In the case of Coq (< 9),
`rocq-core` is just an alias for `coq`, while in the case of Rocq (>= 9),
`rocq-core` is the main Rocq derivation, while `coq` provides
compatibility binaries (`coqc`, `coqtop`, etc.) for packages that still
depend on them.

## Related cairns

- [[nix-reference]]
