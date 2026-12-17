+++
name = "nix-xp-cnsa"
description = "experimental feature cnsa -- Enable support for keys and signatures using algorithms from the Commercial National Security Algorithm (CNSA) Suite: ECDSA P-384 and ML-DSA-44, ML-DSA-65, and ML-DSA-87."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-cnsa"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: cnsa

enable with `experimental-features = cnsa` (or `extra-experimental-features`) in nix.conf.

## availability

| implementation | known feature |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | no |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | no |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | no |

## doc (determinate 3.24.5-main.59ec5e4)

Enable support for keys and signatures using algorithms from the
Commercial National Security Algorithm (CNSA) Suite: ECDSA P-384
and ML-DSA-44, ML-DSA-65, and ML-DSA-87.


Refer to [cnsa tracking issue]() for feature tracking.
