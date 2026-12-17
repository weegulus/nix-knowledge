---
source: cairns/nix-cli-profile-install.md
tags: [nix-ref-generated, nix-ref-cli, nix-profile-install]
type: reference
status: active
verified: 2026-12-08
---

> nix profile install -- install a package into a profile

# nix profile install

`nix profile install installables...`

install a package into a profile

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | no |
| determinate 3.24.5-main.59ec5e4 | no |
| lix 2.95.4 | yes, needs `nix-command` |
| lix 2.96.0 | yes, needs `nix-command` |
| manix 2.37.0pre-5cc4538 | no |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | no |

## flags

- `--priority` *priority*: The priority of the package to install.
- `--profile` *path*: The profile to operate on.
- `--stdin` : Read installables from the standard input. No default installable applied.

## shared flag groups

- Common evaluation options (`nix-cli-flags-common-evaluation-options`): `--arg`, `--argstr`, `--debugger`, `--eval-store`, `--impure`, `--include`, `--override-flake`
- Common flake-related options (`nix-cli-flags-common-flake-related-options`): `--commit-lock-file`, `--inputs-from`, `--no-registries`, `--no-update-lock-file`, `--no-write-lock-file`, `--output-lock-file`, `--override-input`, `--reference-lock-file`
- Miscellaneous global options (`nix-cli-flags-miscellaneous-global-options`): `--repair`
- Options that change the interpretation of [installables](@docroot@/command-ref/new-cli/nix.md#installables) (`nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2`): `--expr`, `--file`

## doc (lix 2.95.4, lix 2.96.0)

**Note:** this command's interface is based heavily around [*installables*](./nix.md#installables), which you may want to read about first (`nix --help`).

# Examples

* Install a package from Nixpkgs:

  ```console
  # nix profile install nixpkgs#hello
  ```

* Install a package from a specific branch of Nixpkgs:

  ```console
  # nix profile install nixpkgs/release-20.09#hello
  ```

* Install a package from a specific revision of Nixpkgs:

  ```console
  # nix profile install nixpkgs/d73407e8e6002646acfdef0e39ace088bacc83da#hello
  ```

* Install a specific output of a package:

  ```console
  # nix profile install nixpkgs#bash^man
  ```


# Description

This command adds [*installables*](./nix.md#installables) to a Nix profile.

## Related cairns

- [[nix-reference]]
- [[nix-cli-flags-common-evaluation-options]]
- [[nix-cli-flags-common-flake-related-options]]
- [[nix-cli-flags-miscellaneous-global-options]]
- [[nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2]]
- [[nix-cli-profile]]
