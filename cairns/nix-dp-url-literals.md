+++
name = "nix-dp-url-literals"
description = "deprecated language feature url-literals -- *URL literals* are unquoted string literals containing URLs directly as part of the Nix language syntax."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-dp", "dp-url-literals"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# deprecated feature: url-literals

re-allow with `extra-deprecated-features = url-literals` in nix.conf (Lix's deprecation mechanism).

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

*URL literals* are unquoted string literals containing URLs directly as part of the Nix language syntax.
This was deprecated because it needlessly complicates the syntax for the little benefit of merely saving two characters.
Additionally, it is a cause of inconsistencies in the language: `x:x` is a (URL) string but `x: x` and `_:x` are functions.

To fix this, put the URL in string quotation marks instead: `{ url = https://github.com/NixOS/nixpkgs; }` → `{ url = "https://github.com/NixOS/nixpkgs"; }`
