+++
name = "nix-dp-rec-set-merges"
description = "deprecated language feature rec-set-merges -- Parsetime attribute set merging, as done e.g."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-dp", "dp-rec-set-merges"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# deprecated feature: rec-set-merges

re-allow with `extra-deprecated-features = rec-set-merges` in nix.conf (Lix's deprecation mechanism).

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

Parsetime attribute set merging, as done e.g. by `{ foo.bar = 1; foo.baz = 2; }`, has confusing semantics when only one of the attribute sets is marked as recursive:
Whether the merged attrs is marked as recursive or not is dependent on the declaration order because of implementation quirks.
Because the merging behavior is relevant for the check for missing or duplicate attributes, this can have confusing second-order effects.
See <https://github.com/NixOS/nix/issues/9020> for more examples.
Because the parser cannot be fixed without introducing breaking changes to the language, a check has been introduced to forbid all code that would trigger the confusing behavior:
Two attributes can be merged only if both or neither of them are marked as recursive.

To fix this, manually perform the merge by moving the affected attribute declarations.
