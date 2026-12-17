---
source: cairns/nix-man-development-testing-installer-tests.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-testing-installer-tests

> nix 2.35.6+jobserver (live) manual, development/testing.md: Installer tests -- GitHub Actions CI in the Nix repository also tests the installer on PRs.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/testing.md`
url: https://nix.dev/manual/nix/latest/development/testing.html

## Installer tests

GitHub Actions CI in the Nix repository also tests the installer on PRs. It does not require additional setup and utilises [GHA Artifacts](https://docs.github.com/en/actions/tutorials/store-and-share-data) and can be run in any Nix repository fork.

- The `tests` job generates installers for the platforms below and uploads them as an artifact:
  - `x86_64-linux`
  - `aarch64-darwin`

- The `installer_test` job (which runs on Linux and macOS) will try to install Nix with the cached installer and run a trivial Nix command.
- Both the scripted installer and the [standalone Rust-based installer](https://github.com/NixOS/nix-installer) are tested.

You can generate the installer tarball and script manually by running `nix build .#hydraJobs.installerScriptForGHA.<system-double>`.

## Related cairns

- [[nix-reference]]
