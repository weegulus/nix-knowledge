+++
name = "nix-dp-floating-without-zero"
description = "deprecated language feature floating-without-zero -- The short-hand notation for floating point numbers `.123` instead of `0.123` is deprecated."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-dp", "dp-floating-without-zero"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# deprecated feature: floating-without-zero

re-allow with `extra-deprecated-features = floating-without-zero` in nix.conf (Lix's deprecation mechanism).

## availability

| implementation | known |
|---|---|
| nix 2.35.6+jobserver (live) | no (no deprecated-features mechanism dumped) |
| nix 2.36.0 | no (no deprecated-features mechanism dumped) |
| determinate 3.24.5-main.59ec5e4 | no (no deprecated-features mechanism dumped) |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | no (no deprecated-features mechanism dumped) |
| nixdram 2.36.0-4 | no (no deprecated-features mechanism dumped) |
| nixsuper 2.35.0pre-b327961 | no (no deprecated-features mechanism dumped) |

## doc (lix 2.95.4, lix 2.96.0)

The short-hand notation for floating point numbers `.123` instead of `0.123` is deprecated.
Floating point literals are seldomly used, and saving one character adds little benefit.
This deprecation will free the syntax for possible future new language feature (See NixOS RFC 181).

To fix this, add a zero before the dot.
