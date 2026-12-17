---
source: cairns/nix-man-installation-installing-binary-multi-user-installation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-installation-installing-binary-multi-user-installation

> nix 2.35.6+jobserver (live) manual, installation/installing-binary.md: Multi User Installation -- The multi-user Nix installation creates system users and a system service for the Nix daemon.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/installation/installing-binary.md`
url: https://nix.dev/manual/nix/latest/installation/installing-binary.html

# Multi User Installation

The multi-user Nix installation creates system users and a system service for the Nix daemon.

Supported systems:

- Linux running systemd, with SELinux disabled
- macOS

To explicitly instruct the installer to perform a multi-user installation on your system:

```console
$ bash <(curl -L https://nixos.org/nix/install) --daemon
```

You can run this under your usual user account or `root`.
The script will invoke `sudo` as needed.

## Related cairns

- [[nix-reference]]
