---
source: cairns/nix-man-glossary-purity.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

> nix 2.35.6+jobserver (live) glossary: purity -- The assumption that equal Nix derivations when run always produce the same output.

# glossary: purity

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/glossary.md`

- [purity]{#gloss-purity}

  The assumption that equal Nix derivations when run always produce
  the same output. This cannot be guaranteed in general (e.g., a
  builder can rely on external inputs such as the network or the
  system time) but the Nix model assumes it.

## Related cairns

- [[nix-reference]]
