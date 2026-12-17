+++
name = "nix-dp-floor-ceil-corrupt-integers"
description = "deprecated language feature floor-ceil-corrupt-integers -- Allow `builtins.floor` and `builtins.ceil` to corrupt integer inputs outside of the safe range to store in floats without precision loss (as in previous versions) rather than throwing an evaluation..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-dp", "dp-floor-ceil-corrupt-integers"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# deprecated feature: floor-ceil-corrupt-integers

re-allow with `extra-deprecated-features = floor-ceil-corrupt-integers` in nix.conf (Lix's deprecation mechanism).

## availability

| implementation | known |
|---|---|
| nix 2.35.6+jobserver (live) | no (no deprecated-features mechanism dumped) |
| nix 2.36.0 | no (no deprecated-features mechanism dumped) |
| determinate 3.24.5-main.59ec5e4 | no (no deprecated-features mechanism dumped) |
| lix 2.95.4 | no |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | no (no deprecated-features mechanism dumped) |
| nixdram 2.36.0-4 | no (no deprecated-features mechanism dumped) |
| nixsuper 2.35.0pre-b327961 | no (no deprecated-features mechanism dumped) |

## doc (lix 2.96.0)

Allow `builtins.floor` and `builtins.ceil` to corrupt integer inputs outside of the safe range to store in floats without precision loss (as in previous versions) rather than throwing an evaluation error.

In a future Lix release, `builtins.floor` and `builtins.ceil` will pass through integer inputs unchanged.

See: <https://github.com/NixOS/nix/issues/12899>.
