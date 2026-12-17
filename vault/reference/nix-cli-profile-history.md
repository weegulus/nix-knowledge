---
source: cairns/nix-cli-profile-history.md
tags: [nix-ref-generated, nix-ref-cli, nix-profile-history]
type: reference
status: active
verified: 2026-12-08
---

> nix profile history -- show all versions of a profile

# nix profile history

`nix profile history `

show all versions of a profile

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
- `--show-source` : Show the locked flake reference of each added, removed or changed package. [only: determinate 3.24.5-main.59ec5e4]

## shared flag groups

- Common evaluation options (`nix-cli-flags-common-evaluation-options`): `--arg`, `--arg-from-file`, `--arg-from-stdin`, `--argstr`, `--debugger`, `--eval-store`, `--impure`, `--include`, `--override-flake`
- Miscellaneous global options (`nix-cli-flags-miscellaneous-global-options`): `--repair`

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* Show the changes between each version of your default profile:

  ```console
  # nix profile history
  Version 508 (2020-04-10):
    flake:nixpkgs#legacyPackages.x86_64-linux.awscli: ∅ -> 1.17.13

  Version 509 (2020-05-16) <- 508:
    flake:nixpkgs#legacyPackages.x86_64-linux.awscli: 1.17.13 -> 1.18.211
  ```

# Description

This command shows what packages were added, removed or upgraded
between subsequent versions of a profile. It only shows top-level
packages, not dependencies; for that, use [`nix profile
diff-closures`](./nix3-profile-diff-closures.md).

The addition of a package to a profile is denoted by the string `∅ ->`
*version*, whereas the removal is denoted by *version* `-> ∅`.

## doc (determinate 3.24.5-main.59ec5e4)

# Examples

* Show the changes between each version of your default profile:

  ```console
  # nix profile history
  Version 508 (2020-04-10):
    flake:nixpkgs#legacyPackages.x86_64-linux.awscli: 1.17.13 added

  Version 509 (2020-05-16) <- 508:
    flake:nixpkgs#legacyPackages.x86_64-linux.awscli: 1.17.13 -> 1.18.211
  ```

# Description

This command shows what packages were added, removed or upgraded
between subsequent versions of a profile. It only shows top-level
packages, not dependencies; for that, use [`nix profile
diff-closures`](./nix3-profile-diff-closures.md).

The addition of a package to a profile is denoted by the string
*version* `added`, whereas the removal is denoted by *version* ` removed`.

If a package was replaced by a different store path with the same
version (e.g. because it was rebuilt against a newer version of a
dependency), this is denoted by *version* `changed`.

With `--show-source`, the locked flake reference of each package
is shown as well. For a package that was upgraded or changed, the old
and new references are shown:

  ```console
  # nix profile history --show-source
  ...
  Version 510 (2020-05-20) <- 509:
    flake:nixpkgs#legacyPackages.x86_64-linux.awscli: 1.18.211 changed (github:NixOS/nixpkgs/6fd8c75 -> github:NixOS/nixpkgs/ffc5e35)
  ```

## Related cairns

- [[nix-reference]]
- [[nix-cli-flags-common-evaluation-options]]
- [[nix-cli-flags-miscellaneous-global-options]]
- [[nix-cli-profile]]
