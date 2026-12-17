+++
name = "nix-man-store-derivation-outputs-content-address-floating-content-addressing"
description = "nix 2.35.6+jobserver (live) manual, store/derivation/outputs/content-address.md: (Floating) Content-Addressing -- Warning This is part of an experimental feature."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/derivation/outputs/content-address.md`
url: https://nix.dev/manual/nix/latest/store/derivation/outputs/content-address.html#floating

## (Floating) Content-Addressing {#floating}

> **Warning**
> This is part of an [experimental feature](https://nix.dev/manual/nix/latest/development/experimental-features.html).
>
> To use this type of output addressing, you must enable the
> [`ca-derivations`][xp-feature-ca-derivations] experimental feature.
> For example, in [nix.conf](https://nix.dev/manual/nix/latest/command-ref/conf-file.html) you could add:
>
> ```
> extra-experimental-features = ca-derivations
> ```

With this experimemental feature enabled, derivation outputs can also be content-addressed *without* fixing in the output spec what the outputs' content address must be.
