+++
name = "nix-dp-rec-set-overrides"
description = "deprecated language feature rec-set-overrides -- The magic symbol `__overrides` in recursive attribute sets is deprecated."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-dp", "dp-rec-set-overrides"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# deprecated feature: rec-set-overrides

re-allow with `extra-deprecated-features = rec-set-overrides` in nix.conf (Lix's deprecation mechanism).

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

The magic symbol `__overrides` in recursive attribute sets is deprecated.
It was introduced in the early days of the language before the widespread use of overlays and is not needed anymore.

To fix this, use fix point functions (e.g. `lib.fix` in Nixpkgs) instead.
