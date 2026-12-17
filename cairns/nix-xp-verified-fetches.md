+++
name = "nix-xp-verified-fetches"
description = "experimental feature verified-fetches -- Enables verification of git commit signatures through the `fetchGit` built-in."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-verified-fetches"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: verified-fetches

enable with `experimental-features = verified-fetches` (or `extra-experimental-features`) in nix.conf.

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

Enables verification of git commit signatures through the [`fetchGit`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-fetchGit) built-in.


Refer to [verified-fetches tracking issue](https://github.com/NixOS/nix/milestone/48) for feature tracking.
