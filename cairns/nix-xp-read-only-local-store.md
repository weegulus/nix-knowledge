+++
name = "nix-xp-read-only-local-store"
description = "experimental feature read-only-local-store -- Allow the use of the `read-only` parameter in local store URIs."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-read-only-local-store"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: read-only-local-store

enable with `experimental-features = read-only-local-store` (or `extra-experimental-features`) in nix.conf.

## availability

| implementation | known feature |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Allow the use of the `read-only` parameter in [local store](https://nix.dev/manual/nix/latest/store/types/local-store.html) URIs.


Refer to [read-only-local-store tracking issue](https://github.com/NixOS/nix/milestone/46) for feature tracking.

## doc (lix 2.95.4, lix 2.96.0)

Allow the use of the `read-only` parameter in [local store](https://docs.lix.systems/manual/lix/stable/command-ref/new-cli/nix3-help-stores.html#local-store) URIs.
