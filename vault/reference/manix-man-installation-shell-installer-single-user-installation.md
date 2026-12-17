---
source: cairns/manix-man-installation-shell-installer-single-user-installation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-installation-shell-installer-single-user-installation

> manix 2.37.0pre-5cc4538 manual, installation/shell-installer.md: Single User Installation -- To explicitly select a single-user installation on your system:

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/installation/shell-installer.md`

# Single User Installation

To explicitly select a single-user installation on your system:

```console
$ bash <(curl -L https://channels.nixos.org/nix-latest/install) --no-daemon
```

In a single-user installation, `/nix` is owned by the invoking user.
The script will invoke `sudo` to create `/nix` if it doesn’t already exist.
If you don’t have `sudo`, manually create `/nix` as `root`:

```console
$ su root
# mkdir /nix
# chown alice /nix
```

## Related cairns

- [[nix-reference]]
