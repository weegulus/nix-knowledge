+++
name = "nix-xp-repl-automation"
description = "experimental feature repl-automation -- Makes the repl not use editline, print ENQ (U+0005) when ready for a command, and take commands followed by newline."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-repl-automation"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: repl-automation

enable with `experimental-features = repl-automation` (or `extra-experimental-features`) in nix.conf.

## availability

| implementation | known feature |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | no |
| determinate 3.24.5-main.59ec5e4 | no |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | no |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | no |

## doc (lix 2.95.4)

Makes the repl not use editline, print ENQ (U+0005) when ready for a command, and take commands followed by newline.

## doc (lix 2.96.0)

Makes the repl not use a line editor, print ENQ (U+0005) when ready for a command, and take commands followed by newline.
