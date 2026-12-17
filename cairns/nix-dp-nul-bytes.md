+++
name = "nix-dp-nul-bytes"
description = "deprecated language feature nul-bytes -- Raw NUL bytes (`\\0`) in Nix string literals are deprecated."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-dp", "dp-nul-bytes"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# deprecated feature: nul-bytes

re-allow with `extra-deprecated-features = nul-bytes` in nix.conf (Lix's deprecation mechanism).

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

Raw NUL bytes (`\0`) in Nix string literals are deprecated.
