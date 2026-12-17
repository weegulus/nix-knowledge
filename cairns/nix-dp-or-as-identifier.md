+++
name = "nix-dp-or-as-identifier"
description = "deprecated language feature or-as-identifier -- Back when the `or` operator was introduced, instead of making it a proper keyword, the syntax was adapted in attempt of making it a context-sensitive keyword without disrupting existing code."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-dp", "dp-or-as-identifier"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# deprecated feature: or-as-identifier

re-allow with `extra-deprecated-features = or-as-identifier` in nix.conf (Lix's deprecation mechanism).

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

Back when the `or` operator was introduced, instead of making it a proper keyword, the syntax was adapted in attempt of making it a context-sensitive keyword without disrupting existing code.
This attempt has backfired, because it causes glitches in the operator precedence when a variable is called `or`:
`let or = 1; in [ (x: x) or ]` evaluates to a list with one element, but `let nor = 1; in [ (x: x) nor ]` evaluates to a list with two elements.
These old backwards compatibility hacks are deprecated in favor of treating `or` as a full language keyword.

To fix this, rename affected attributes or put the attribute name in quotes (`"or"`).
