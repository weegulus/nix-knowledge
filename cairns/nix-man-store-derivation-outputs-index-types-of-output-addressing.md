+++
name = "nix-man-store-derivation-outputs-index-types-of-output-addressing"
description = "nix 2.35.6+jobserver (live) manual, store/derivation/outputs/index.md: Types of output addressing -- The main information contained in an output specification is how the derivation output is addressed."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/derivation/outputs/index.md`
url: https://nix.dev/manual/nix/latest/store/derivation/outputs/index.html

## Types of output addressing

The main information contained in an output specification is how the derivation output is addressed.
In particular, the specification decides:

- whether the output is [content-addressed](./content-address.md) or [input-addressed](./input-address.md)

- if the content is content-addressed, how is it content addressed

- if the content is content-addressed, [what is its content address](./content-address.md#fixed) (and thus what is its [store path])
