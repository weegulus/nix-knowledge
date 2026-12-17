+++
name = "manix-man-store-derivation-outputs-index-output-checks"
description = "manix 2.37.0pre-5cc4538 manual, store/derivation/outputs/index.md: Output checks -- In addition to the output specification above, a derivation may mandate additional *checks* on its outputs: properties that must hold for the produced store..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/store/derivation/outputs/index.md`

## Output checks {#output-checks}

In addition to the output specification above, a derivation may mandate additional *checks* on its outputs:
properties that must hold for the produced store objects in order for the build to be considered successful.
Checks may be specified separately for each output, or once for all outputs of the derivation.
