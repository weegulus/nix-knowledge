+++
name = "nix-cli-profile-wipe-history"
description = "nix profile wipe-history -- delete non-current versions of a profile"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-profile-wipe-history"]
related = ["nix-reference", "nix-cli-profile"]
status = "active"
verified = "2026-12-08"
+++

# nix profile wipe-history

`nix profile wipe-history `

delete non-current versions of a profile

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
- `--older-than` *age*: Delete versions older than the specified age. *age* must be in the format *N*`d`, where *N* denotes a number of days.
- `--profile` *path*: The profile to operate on.

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* Delete all versions of the default profile older than 100 days:

  ```console
  # nix profile wipe-history --profile /tmp/profile --older-than 100d
  removing profile version 515
  removing profile version 514
  ```

# Description

This command deletes non-current versions of a profile, making it
impossible to roll back to these versions. By default, all non-current
versions are deleted. With `--older-than` *N*`d`, all non-current
versions older than *N* days are deleted.
