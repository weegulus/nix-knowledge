+++
name = "nix-man-glossary-fixed-output-derivation"
description = "nix 2.35.6+jobserver (live) glossary: fixed-output-derivation -- A [store derivation] where a cryptographic hash of the [output] is determined in advance using the `outputHash` attribute, and where the `builder` executable has access to the network."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# glossary: fixed-output-derivation

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/glossary.md`

- [fixed-output derivation]{#gloss-fixed-output-derivation} (FOD)

  A [store derivation] where a cryptographic hash of the [output] is determined in advance using the [`outputHash`](./language/advanced-attributes.md#adv-attr-outputHash) attribute, and where the [`builder`](https://nix.dev/manual/nix/latest/language/derivations.html#attr-builder) executable has access to the network.
