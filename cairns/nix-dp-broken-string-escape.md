+++
name = "nix-dp-broken-string-escape"
description = "deprecated language feature broken-string-escape -- In Nix, string literals define syntax for escaping special characters like `\\n`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-dp", "dp-broken-string-escape"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# deprecated feature: broken-string-escape

re-allow with `extra-deprecated-features = broken-string-escape` in nix.conf (Lix's deprecation mechanism).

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

In Nix, string literals define syntax for escaping special characters like `\n`.
Only a limited set of escape rules are defined.
All characters without defined escape sequence escape "as themselves", e.g. `"\f"` becomes simply `f` instead of a form feed character.
Using these fallback escape sequences is now deprecated, because all usage sites in the wild found so far have been proven to be erroneous,
where the string did not end up the way the author likely intended.
For example when writing a regex in Nix, `"\."` will evaluate to the pattern `.` instead of the probably intended `\.` for matching a literal dot character, for which `"\\."` would have been correct instead.

To fix this, carefully evaluate each usage site for its intended usage and either remove the backslash or add a second backslash depending on the context.
