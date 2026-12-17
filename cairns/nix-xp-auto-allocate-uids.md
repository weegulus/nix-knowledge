+++
name = "nix-xp-auto-allocate-uids"
description = "experimental feature auto-allocate-uids -- Allows Nix to automatically pick UIDs for builds, rather than creating `nixbld*` user accounts."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-auto-allocate-uids"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: auto-allocate-uids

enable with `experimental-features = auto-allocate-uids` (or `extra-experimental-features`) in nix.conf.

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

Allows Nix to automatically pick UIDs for builds, rather than creating
`nixbld*` user accounts. See the [`auto-allocate-uids`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-auto-allocate-uids) setting for details.


Refer to [auto-allocate-uids tracking issue](https://github.com/NixOS/nix/milestone/34) for feature tracking.

## doc (lix 2.95.4, lix 2.96.0)

Allows Nix to automatically pick UIDs for builds, rather than creating
`nixbld*` user accounts. See the [`auto-allocate-uids`](../command-ref/conf-file.md#conf-auto-allocate-uids) setting for details.

## what it gates

### nix 2.35.6+jobserver (live)

- global flag `--auto-allocate-uids`
- global flag `--no-auto-allocate-uids`
- setting `auto-allocate-uids`

### nix 2.36.0

- global flag `--auto-allocate-uids`
- global flag `--no-auto-allocate-uids`
- setting `auto-allocate-uids`

### determinate 3.24.5-main.59ec5e4

- global flag `--auto-allocate-uids`
- global flag `--no-auto-allocate-uids`
- setting `auto-allocate-uids`

### lix 2.95.4

- setting `auto-allocate-uids`
- setting `id-count`
- setting `start-id`

### lix 2.96.0

- setting `auto-allocate-uids`
- setting `id-count`
- setting `start-id`

### manix 2.37.0pre-5cc4538

- global flag `--auto-allocate-uids`
- global flag `--no-auto-allocate-uids`
- setting `auto-allocate-uids`

### nixdram 2.36.0-4

- global flag `--auto-allocate-uids`
- global flag `--no-auto-allocate-uids`
- setting `auto-allocate-uids`

### nixsuper 2.35.0pre-b327961

- global flag `--auto-allocate-uids`
- global flag `--no-auto-allocate-uids`
- setting `auto-allocate-uids`
