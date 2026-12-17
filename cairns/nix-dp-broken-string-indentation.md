+++
name = "nix-dp-broken-string-indentation"
description = "deprecated language feature broken-string-indentation -- Allow indented strings (those starting with `''`) even when the indentation stripping will produce incorrect and probably unintended results."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-dp", "dp-broken-string-indentation"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# deprecated feature: broken-string-indentation

re-allow with `extra-deprecated-features = broken-string-indentation` in nix.conf (Lix's deprecation mechanism).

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

Allow indented strings (those starting with  `''`) even when the indentation stripping will produce incorrect and probably unintended results.
Affected strings are:

- Single line indented strings that start with whitespace: `''    foo''` will be stripped of its leading space to `foo`.
  To fix this, convert the string to `"` or manually concatenate in the leading whitespace.
- Multi line indented strings with text on the first line:
  ```
  ''foo
    bar
  ''

  ```
  Having text on the first line here will completely disable the indentation stripping, which is unlikely desired.
  To fix this, move the contents of the first line down by one line.
