+++
name = "nix-cli-profile-diff-closures"
description = "nix profile diff-closures -- show the closure difference between each version of a profile"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-profile-diff-closures"]
related = ["nix-reference", "nix-cli-profile"]
status = "active"
verified = "2026-12-08"
+++

# nix profile diff-closures

`nix profile diff-closures `

show the closure difference between each version of a profile

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes, needs `nix-command` |
| nix 2.36.0 | yes, needs `nix-command` |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes, needs `nix-command` |
| lix 2.96.0 | yes, needs `nix-command` |
| manix 2.37.0pre-5cc4538 | yes, needs `nix-command` |
| nixdram 2.36.0-4 | yes, needs `nix-command` |
| nixsuper 2.35.0pre-b327961 | yes, needs `nix-command` |

## flags

- `--profile` *path*: The profile to operate on.

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* Show what changed between each version of the NixOS system
  profile:

  ```console
  # nix profile diff-closures --profile /nix/var/nix/profiles/system
  Version 13 -> 14:
    acpi-call: 2020-04-07-5.8.13 → 2020-04-07-5.8.14
    aws-sdk-cpp: -6723.1 KiB
    …

  Version 14 -> 15:
    acpi-call: 2020-04-07-5.8.14 → 2020-04-07-5.8.16
    attica: -996.2 KiB
    breeze-icons: -78713.5 KiB
    brotli: 1.0.7 → 1.0.9, +44.2 KiB
  ```

# Description

This command shows the difference between the closures of subsequent
versions of a profile. See [`nix store
diff-closures`](./nix3-store-diff-closures.md) for details.
