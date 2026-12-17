---
source: cairns/manix-man-glossary-locking.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

> manix 2.37.0pre-5cc4538 glossary: locking -- In package management, *locking* is the concept or process of creating a lock file, which maps each mutable evaluation input to an immutable reference, so that future evaluations resolve to the sam...

# glossary: locking

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/glossary.md`

- [locking]{#gloss-locking}

  In package management, *locking* is the concept or process of creating a lock file, which maps each mutable evaluation input to an immutable reference, so that future evaluations resolve to the same immutable versions rather than whatever the mutable references currently point to.

## Related cairns

- [[nix-reference]]
