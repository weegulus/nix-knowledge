---
source: cairns/nix-cli-profile-upgrade.md
tags: [nix-ref-generated, nix-ref-cli, nix-profile-upgrade]
type: reference
status: active
verified: 2026-12-08
---

> nix profile upgrade -- upgrade packages using their most recent flake

# nix profile upgrade

`nix profile upgrade [elements...]`

upgrade packages using their most recent flake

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

- `--all` : Match all packages in the profile. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--default-flake-schemas` *flake-ref*: The URL of the flake providing default flake schema definitions. [only: determinate 3.24.5-main.59ec5e4]
- `--dry-run` : Show what this command would do without doing it. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--profile` *path*: The profile to operate on.
- `--regex` *pattern*: A regular expression to match one or more packages in the profile. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]

## shared flag groups

- Common evaluation options (`nix-cli-flags-common-evaluation-options`): `--arg`, `--arg-from-file`, `--arg-from-stdin`, `--argstr`, `--debugger`, `--eval-store`, `--impure`, `--include`, `--override-flake`
- Common flake-related options (`nix-cli-flags-common-flake-related-options`): `--commit-lock-file`, `--inputs-from`, `--no-registries`, `--no-update-lock-file`, `--no-write-lock-file`, `--output-lock-file`, `--override-input`, `--recreate-lock-file`, `--reference-lock-file`, `--update-input`
- Miscellaneous global options (`nix-cli-flags-miscellaneous-global-options`): `--repair`
- Options that change the interpretation of [installables](@docroot@/command-ref/new-cli/nix.md#installables) (`nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2`): `--apply-to-installable`, `--call-package`, `--expr`, `--file`, `--override`, `--override-attrs`, `--override-from`, `--override-pkg`, `--with`

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* Upgrade all packages that were installed using an unlocked flake
  reference:

  ```console
  # nix profile upgrade --all
  ```

* Upgrade a specific package by name:

  ```console
  # nix profile upgrade hello
  ```

* Upgrade all packages that include 'vim' in their name:

  ```console
  # nix profile upgrade --regex '.*vim.*'
  ```

* Show what packages would be upgraded, without actually upgrading:

  ```console
  # nix profile upgrade --all --dry-run
  ```

# Description

This command upgrades a previously installed package in a Nix profile,
by fetching and evaluating the latest version of the flake from which
the package was installed.

> **Warning**
>
> This only works if you used an *unlocked* flake reference at
> installation time, e.g. `nixpkgs#hello`. It does not work if you
> used a *locked* flake reference
> (e.g. `github:NixOS/nixpkgs/13d0c311e3ae923a00f734b43fd1d35b47d8943a#hello`),
> since in that case the "latest version" is always the same.

## doc (lix 2.95.4, lix 2.96.0)

**Note**: unlike [`nix profile install`](./nix3-profile-install.md), this command does *not* take installables.

# Examples

* Upgrade all packages that were installed using an unlocked flake
  reference:

  ```console
  # nix profile upgrade '.*'
  ```

* Upgrade a specific package by name:

  ```console
  # nix profile upgrade hello
  ```

  ```console
  # nix profile upgrade packages.x86_64-linux.hello
  ```

# Description

This command upgrades a previously installed package in a Nix profile,
by fetching and evaluating the latest version of the flake from which
the package was installed.

> **Warning**
>
> This only works if you used an *unlocked* flake reference at
> installation time, e.g. `nixpkgs#hello`. It does not work if you
> used a *locked* flake reference
> (e.g. `github:NixOS/nixpkgs/13d0c311e3ae923a00f734b43fd1d35b47d8943a#hello`),
> since in that case the "latest version" is always the same.

## Related cairns

- [[nix-reference]]
- [[nix-cli-flags-common-evaluation-options]]
- [[nix-cli-flags-common-flake-related-options]]
- [[nix-cli-flags-miscellaneous-global-options]]
- [[nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2]]
- [[nix-cli-profile]]
