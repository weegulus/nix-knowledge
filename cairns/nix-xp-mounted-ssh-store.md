+++
name = "nix-xp-mounted-ssh-store"
description = "experimental feature mounted-ssh-store -- Allow the use of the `mounted SSH store`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-mounted-ssh-store"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: mounted-ssh-store

enable with `experimental-features = mounted-ssh-store` (or `extra-experimental-features`) in nix.conf.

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

Allow the use of the [`mounted SSH store`](https://nix.dev/manual/nix/latest/command-ref/new-cli/nix3-help-stores.html#experimental-ssh-store-with-filesystem-mounted).


Refer to [mounted-ssh-store tracking issue](https://github.com/NixOS/nix/milestone/43) for feature tracking.

## what it gates

### nix 2.35.6+jobserver (live)

- flag `--process-ops` of `nix daemon`
- store type Experimental SSH Store with filesystem mounted

### nix 2.36.0

- store type Experimental SSH Store with filesystem mounted

### determinate 3.24.5-main.59ec5e4

- flag `--process-ops` of `nix daemon`
- store type Experimental SSH Store with filesystem mounted

### manix 2.37.0pre-5cc4538

- store type Experimental SSH Store with filesystem mounted

### nixdram 2.36.0-4

- store type Experimental SSH Store with filesystem mounted

### nixsuper 2.35.0pre-b327961

- flag `--process-ops` of `nix daemon`
- store type Experimental SSH Store with filesystem mounted
