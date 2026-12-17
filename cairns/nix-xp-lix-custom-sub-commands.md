+++
name = "nix-xp-lix-custom-sub-commands"
description = "experimental feature lix-custom-sub-commands -- Allows Lix to invoke a custom command via its main binary `lix`, i.e."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-lix-custom-sub-commands"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: lix-custom-sub-commands

enable with `experimental-features = lix-custom-sub-commands` (or `extra-experimental-features`) in nix.conf.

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

## doc (lix 2.95.4, lix 2.96.0)

Allows Lix to invoke a custom command via its main binary `lix`, i.e. `lix-foo` gets invoked when `lix foo` is executed.
