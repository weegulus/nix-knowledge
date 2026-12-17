+++
name = "nix-xp-external-builders"
description = "experimental feature external-builders -- Enables support for external builders / sandbox providers."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-external-builders"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: external-builders

enable with `experimental-features = external-builders` (or `extra-experimental-features`) in nix.conf.

## availability

| implementation | known feature |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Enables support for external builders / sandbox providers.


Refer to [external-builders tracking issue](https://github.com/NixOS/nix/milestone/62) for feature tracking.
