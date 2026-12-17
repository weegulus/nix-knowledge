+++
name = "nix-cli-upgrade-nix"
description = "nix upgrade-nix -- upgrade Nix to the latest stable version"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-upgrade-nix"]
related = ["nix-reference", "nix-cli-flags-common-evaluation-options", "nix-cli-flags-miscellaneous-global-options"]
status = "active"
verified = "2026-12-08"
+++

# nix upgrade-nix

`nix upgrade-nix `

upgrade Nix to the latest stable version

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## flags

- `--dry-run` : Show what this command would do without doing it.
- `--nix-store-paths-url` *url*: The URL of the file that contains the store paths of the latest Nix release. [only: nix 2.35.6+jobserver (live), nix 2.36.0, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--profile` / `-p` *profile-dir*: The path to the Nix profile to upgrade. [only: nix 2.35.6+jobserver (live), nix 2.36.0, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--store-path` *store-path*: A specific store path to upgrade Nix to [only: lix 2.95.4, lix 2.96.0]

## shared flag groups

- Common evaluation options (`nix-cli-flags-common-evaluation-options`): `--arg`, `--argstr`, `--debugger`, `--eval-store`, `--impure`, `--include`, `--override-flake`
- Miscellaneous global options (`nix-cli-flags-miscellaneous-global-options`): `--repair`

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* Upgrade Nix to the stable version declared in Nixpkgs:

  ```console
  # nix upgrade-nix
  ```

* Upgrade Nix in a specific profile:

  ```console
  # nix upgrade-nix --profile ~alice/.local/state/nix/profiles/profile
  ```

# Description

This command upgrades Nix to the stable version.

By default, the latest stable version is defined by Nixpkgs, in
[nix-fallback-paths.nix](https://github.com/NixOS/nixpkgs/raw/master/nixos/modules/installer/tools/nix-fallback-paths.nix)
and updated manually. It may not always be the latest tagged release.

By default, it locates the directory containing the `nix` binary in the `$PATH`
environment variable. If that directory is a Nix profile, it will
upgrade the `nix` package in that profile to the latest stable binary
release.

You cannot use this command to upgrade Nix in the system profile of a
NixOS system (that is, if `nix` is found in `/run/current-system`).

## doc (determinate 3.24.5-main.59ec5e4)

# Description

This command isn't available in Determinate Nix but is present in order to guide
users to the new upgrade path.

Use `sudo determinate-nixd upgrade` to upgrade Determinate Nix on systems that manage it imperatively.
In practice, this is any system that isn't running NixOS.

## doc (lix 2.95.4, lix 2.96.0)

# Examples

* Upgrade Nix to the stable version declared in Nixpkgs:

  ```console
  # nix upgrade-nix
  ```

* Upgrade Nix in a specific profile:

  ```console
  # nix upgrade-nix --profile ~alice/.local/state/nix/profiles/profile
  ```

# Description

This command upgrades Lix to the latest stable version.
This stable version is defined in [the Lix manifest](https://releases.lix.systems/manifest.nix)
and updated manually. It may not always be the latest tagged release.

By default, it locates the directory containing the `nix` binary in the `$PATH`
environment variable. If that directory is a Nix profile, it will
upgrade the `nix` package in that profile to the latest stable binary
release.

You cannot use this command to upgrade Nix in the system profile of a
NixOS system (that is, if `nix` is found in `/run/current-system`).
