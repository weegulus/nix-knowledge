+++
name = "nix-xp-local-overlay-store"
description = "experimental feature local-overlay-store -- Allow the use of local overlay store."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-local-overlay-store"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: local-overlay-store

enable with `experimental-features = local-overlay-store` (or `extra-experimental-features`) in nix.conf.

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

Allow the use of [local overlay store](https://nix.dev/manual/nix/latest/command-ref/new-cli/nix3-help-stores.html#experimental-local-overlay-store).


Refer to [local-overlay-store tracking issue](https://github.com/NixOS/nix/milestone/50) for feature tracking.

## what it gates

### nix 2.35.6+jobserver (live)

- command `nix store roots-daemon`
- store type Experimental Local Overlay Store

### nix 2.36.0

- command `nix store roots-daemon`
- store type Experimental Local Overlay Store

### determinate 3.24.5-main.59ec5e4

- command `nix store roots-daemon`
- store type Experimental Local Overlay Store

### manix 2.37.0pre-5cc4538

- command `nix store roots-daemon`
- store type Experimental Local Overlay Store

### nixdram 2.36.0-4

- command `nix store roots-daemon`
- store type Experimental Local Overlay Store

### nixsuper 2.35.0pre-b327961

- command `nix store roots-daemon`
- store type Experimental Local Overlay Store
