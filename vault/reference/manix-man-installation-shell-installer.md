---
source: cairns/manix-man-installation-shell-installer.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-installation-shell-installer

> manix 2.37.0pre-5cc4538 manual, installation/shell-installer.md: Installing with the Shell Installer -- For the recommended Nix Installer on supported platforms, see Installation.

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/installation/shell-installer.md`

# Installing with the Shell Installer

For the recommended Nix Installer on supported platforms, see [Installation](index.md).
This page documents the shell installer, including single-user installations and platforms not supported by the Nix Installer.

> **Updating to macOS 15 Sequoia**
>
> If you recently updated to macOS 15 Sequoia and are getting
> ```console
> error: the user '_nixbld1' in the group 'nixbld' does not exist
> ```
> when running Nix commands, refer to GitHub issue [NixOS/nix#10892](https://github.com/NixOS/nix/issues/10892) for instructions to fix your installation without reinstalling.

To install the latest version Nix, run the following command:

```console
$ curl -L https://channels.nixos.org/nix-latest/install | sh
```

This performs the default type of installation for your platform:

- [Multi-user](#multi-user-installation):
  - Linux with systemd and without SELinux
  - macOS
- [Single-user](#single-user-installation):
  - Linux without systemd
  - Linux with SELinux

We recommend the multi-user installation if it supports your platform and you can authenticate with `sudo`.

The installer can be configured with various command line arguments and environment variables.
To show available command line flags:

```console
$ curl -L https://channels.nixos.org/nix-latest/install | sh -s -- --help
```

To check what it does and how it can be customised further, [download and edit the second-stage installation script](#installing-from-a-binary-tarball).

## Related cairns

- [[nix-reference]]
