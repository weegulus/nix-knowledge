+++
name = "nix-cli-profile-rollback"
description = "nix profile rollback -- roll back to the previous version or a specified version of a profile"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-profile-rollback"]
related = ["nix-reference", "nix-cli-profile"]
status = "active"
verified = "2026-12-08"
+++

# nix profile rollback

`nix profile rollback `

roll back to the previous version or a specified version of a profile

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

- `--dry-run` : Show what this command would do without doing it.
- `--profile` *path*: The profile to operate on.
- `--to` *version*: The profile version to roll back to.

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* Roll back your default profile to the previous version:

  ```console
  # nix profile rollback
  switching profile from version 519 to 518
  ```

* Switch your default profile to version 510:

  ```console
  # nix profile rollback --to 510
  switching profile from version 518 to 510
  ```

# Description

This command switches a profile to the most recent version older
than the currently active version, or if `--to` *N* is given, to
version *N* of the profile. To see the available versions of a
profile, use `nix profile history`.
