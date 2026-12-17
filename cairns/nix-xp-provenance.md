+++
name = "nix-xp-provenance"
description = "experimental feature provenance -- Enable keeping track of the provenance of store paths."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-provenance"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: provenance

enable with `experimental-features = provenance` (or `extra-experimental-features`) in nix.conf.

## availability

| implementation | known feature |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | no |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | no |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | no |

## doc (determinate 3.24.5-main.59ec5e4)

Enable keeping track of the provenance of store paths.


Refer to [provenance tracking issue]() for feature tracking.

## what it gates

### determinate 3.24.5-main.59ec5e4

- builtin `builtins.derivationWithMeta`
- command `nix provenance`
