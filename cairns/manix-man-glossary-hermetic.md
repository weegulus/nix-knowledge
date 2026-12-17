+++
name = "manix-man-glossary-hermetic"
description = "manix 2.37.0pre-5cc4538 glossary: hermetic -- An evaluation or build process is hermetic when one can mechanically identify the set of all inputs that may affect it."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# glossary: hermetic

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/glossary.md`

- [hermetic]{#gloss-hermetic}

  An evaluation or build process is hermetic when one can mechanically identify the set of all inputs that may affect it.
  At the build level this is achieved by sandboxing; at the evaluation level by restricting impure access (as in [pure evaluation](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-pure-eval)) together with [locking](#gloss-locking) or [pinning](#gloss-pinning) of the fetched inputs, taken transitively over [pure fetches](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#pure-fetch).
