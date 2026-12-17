+++
name = "manix-man-glossary-pinning"
description = "manix 2.37.0pre-5cc4538 glossary: pinning -- Like locking, but a pin only locks a single input."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# glossary: pinning

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/glossary.md`

- [pinning]{#gloss-pinning}

  Like [locking](#gloss-locking), but a pin only locks a single input.
  A pinning solution may manage a collection of pins,
  but serves the bottom-up purpose of fixing an input's reference on demand,
  whereas locking implies a top down approach where all pins are "coerced" into a single place.
  This "coercion" is generally achieved by means of high-level mechanisms such as programming language module systems.
  Nix does not have such a restrictive module system, as even a flake can use expressions that pin or lock on their own.
  It does not rely on the lock being total, but on a transitive fetching property; see [hermeticity](#gloss-hermetic).
