---
source: cairns/manix-man-installation-shell-installer-multi-user-installation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-installation-shell-installer-multi-user-installation

> manix 2.37.0pre-5cc4538 manual, installation/shell-installer.md: Multi User Installation -- The multi-user Nix installation creates system users and a system service for the Nix daemon.

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/installation/shell-installer.md`

# Multi User Installation

The multi-user Nix installation creates system users and a system service for the Nix daemon.

Supported systems:

- Linux running systemd, with SELinux disabled
- macOS

To explicitly instruct the installer to perform a multi-user installation on your system:

```console
$ bash <(curl -L https://channels.nixos.org/nix-latest/install) --daemon
```

You can run this under your usual user account or `root`.
The script will invoke `sudo` as needed.

## Related cairns

- [[nix-reference]]
