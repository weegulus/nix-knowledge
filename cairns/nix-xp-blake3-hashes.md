+++
name = "nix-xp-blake3-hashes"
description = "experimental feature blake3-hashes -- Enables support for BLAKE3 hashes."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-blake3-hashes"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: blake3-hashes

enable with `experimental-features = blake3-hashes` (or `extra-experimental-features`) in nix.conf.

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

Enables support for BLAKE3 hashes.


Refer to [blake3-hashes tracking issue](https://github.com/NixOS/nix/milestone/60) for feature tracking.
