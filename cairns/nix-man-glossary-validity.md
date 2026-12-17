+++
name = "nix-man-glossary-validity"
description = "nix 2.35.6+jobserver (live) glossary: validity -- A store path is valid if all [store object]s in its [closure] can be read from the [store]."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# glossary: validity

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/glossary.md`

- [validity]{#gloss-validity}

  A store path is valid if all [store object]s in its [closure] can be read from the [store].

  For a [local store], this means:
  - The store path leads to an existing [store object] in that [store].
  - The store path is listed in the [Nix database] as being valid.
  - All paths in the store path's [closure] are valid.

  [validity]: #gloss-validity
  [local store]: https://nix.dev/manual/nix/latest/store/types/local-store.html

[Nix language]: ./language/index.md
