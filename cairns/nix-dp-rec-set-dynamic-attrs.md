+++
name = "nix-dp-rec-set-dynamic-attrs"
description = "deprecated language feature rec-set-dynamic-attrs -- Dynamic attrs (attrs with interpolation in the key) are deprecated in `rec` attrsets."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-dp", "dp-rec-set-dynamic-attrs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# deprecated feature: rec-set-dynamic-attrs

re-allow with `extra-deprecated-features = rec-set-dynamic-attrs` in nix.conf (Lix's deprecation mechanism).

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

Dynamic attrs (attrs with interpolation in the key) are deprecated in `rec` attrsets.
This is because the recursive dynamics fundamentally do not work with dynamic attributes,
which is why dynamic attributes are currently evaluated *after* the recursive attributes, and *without* the recursive semantics.
