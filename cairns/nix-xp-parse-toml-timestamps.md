+++
name = "nix-xp-parse-toml-timestamps"
description = "experimental feature parse-toml-timestamps -- Allow parsing of timestamps in builtins.fromTOML."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-parse-toml-timestamps"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: parse-toml-timestamps

enable with `experimental-features = parse-toml-timestamps` (or `extra-experimental-features`) in nix.conf.

## availability

| implementation | known feature |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Allow parsing of timestamps in builtins.fromTOML.


Refer to [parse-toml-timestamps tracking issue](https://github.com/NixOS/nix/milestone/45) for feature tracking.
