+++
name = "nix-man-glossary-derivation"
description = "nix 2.35.6+jobserver (live) glossary: derivation -- A derivation can be thought of as a pure function that produces new [store objects][store object] from existing store objects."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# glossary: derivation

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/glossary.md`

- [derivation]{#gloss-derivation}

  A derivation can be thought of as a [pure function](https://en.wikipedia.org/wiki/Pure_function) that produces new [store objects][store object] from existing store objects.

  Derivations are implemented as [operating system processes that run in a sandbox](https://nix.dev/manual/nix/latest/store/building.html).
  This sandbox by default only allows reading from store objects specified as inputs, and only allows writing to designated [outputs][output] to be [captured as store objects](https://nix.dev/manual/nix/latest/store/building.html#processing-outputs).

  A derivation is typically specified as a [derivation expression] in the [Nix language], and [instantiated][instantiate] to a [store derivation].
  There are multiple ways of obtaining store objects from store derivations, collectively called [realisation][realise].

  [derivation]: #gloss-derivation
