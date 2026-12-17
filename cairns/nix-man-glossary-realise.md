+++
name = "nix-man-glossary-realise"
description = "nix 2.35.6+jobserver (live) glossary: realise -- Ensure a [store path] is [valid][validity]."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# glossary: realise

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/glossary.md`

- [realise]{#gloss-realise}, realisation

  Ensure a [store path] is [valid][validity].

  This can be achieved by:
  - Fetching a pre-built [store object] from a [substituter]
  - [Building](https://nix.dev/manual/nix/latest/store/building.html) the corresponding [store derivation]
  - Delegating to a [remote machine](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-builders) and retrieving the outputs

  See [`nix-store --realise`](https://nix.dev/manual/nix/latest/command-ref/nix-store/realise.html) for a detailed description of the algorithm.

  See also [`nix-build`](./command-ref/nix-build.md) and [`nix build`](./command-ref/new-cli/nix3-build.md) (experimental).

  [realise]: #gloss-realise
