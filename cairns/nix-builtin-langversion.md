+++
name = "nix-builtin-langversion"
description = "builtins.langVersion -- The current version of the Nix language."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-langversion"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.langVersion

`builtins.langVersion` -- constant

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes (integer) |
| nix 2.36.0 | yes (integer) |
| determinate 3.24.5-main.59ec5e4 | yes (integer) |
| lix 2.95.4 | yes (integer) |
| lix 2.96.0 | yes (integer) |
| manix 2.37.0pre-5cc4538 | yes (integer) |
| nixdram 2.36.0-4 | yes (integer) |
| nixsuper 2.35.0pre-b327961 | yes (integer) |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

The current version of the Nix language.

## doc (lix 2.95.4, lix 2.96.0)

The legacy version of the Nix language. Always is `6` on Lix,
matching Nix 2.18.

Code in the Nix language should use other means of feature detection
like detecting the presence of builtins, rather than trying to find
the version of the Nix implementation, as there may be other Nix
implementations with different feature combinations.

If the feature you want to write compatibility code for cannot be
detected by any means, please file a Lix bug.
