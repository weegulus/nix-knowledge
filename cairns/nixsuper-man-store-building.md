+++
name = "nixsuper-man-store-building"
description = "nixsuper 2.35.0pre-b327961 manual, store/building.md: Normalizing derivation inputs -- - Each input must be [realised] prior to building the derivation in question."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/qxln0kp6mi6v66958ipwdc9fcf47h8n7-source/doc/manual/source/store/building.md`

## Normalizing derivation inputs

- Each input must be [realised] prior to building the derivation in question.

[realised]: https://nix.dev/manual/nix/latest/glossary.html#gloss-realise

- Once this is done, the derivation is *normalized*, replacing each input deriving path with its store path, which we now know from realising the input.
