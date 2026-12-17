+++
name = "nix-man-store-derivation-outputs-content-address-compatibility-negotiation"
description = "nix 2.35.6+jobserver (live) manual, store/derivation/outputs/content-address.md: Compatibility negotiation -- Any derivation producing a floating content-addressed output implicitly requires the `ca-derivations` system feature."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/derivation/outputs/content-address.md`
url: https://nix.dev/manual/nix/latest/store/derivation/outputs/content-address.html

### Compatibility negotiation

Any derivation producing a floating content-addressed output implicitly requires the `ca-derivations` [system feature](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-system-features).
This prevents scheduling the building of the derivation on a machine without the experimental feature enabled.
Even once the experimental feature is stabilized, this is still useful in order to be allow using remote builder running odler versions of Nix, or alternative implementations that do not support floating content addressing.
