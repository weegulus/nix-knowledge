+++
name = "nix-xp-cgroups"
description = "experimental feature cgroups -- Allows Nix to execute builds inside cgroups."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-cgroups"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: cgroups

enable with `experimental-features = cgroups` (or `extra-experimental-features`) in nix.conf.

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

Allows Nix to execute builds inside cgroups. See
the [`use-cgroups`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-use-cgroups) setting for details.


Refer to [cgroups tracking issue](https://github.com/NixOS/nix/milestone/36) for feature tracking.

## doc (lix 2.95.4, lix 2.96.0)

Allows Nix to execute builds inside cgroups. See
the [`use-cgroups`](../command-ref/conf-file.md#conf-use-cgroups) setting for details.

## what it gates

### lix 2.95.4

- setting `use-cgroups`

### lix 2.96.0

- setting `use-cgroups`
