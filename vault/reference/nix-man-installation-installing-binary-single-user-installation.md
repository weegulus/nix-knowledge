---
source: cairns/nix-man-installation-installing-binary-single-user-installation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-installation-installing-binary-single-user-installation

> nix 2.35.6+jobserver (live) manual, installation/installing-binary.md: Single User Installation -- To explicitly select a single-user installation on your system:

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/installation/installing-binary.md`
url: https://nix.dev/manual/nix/latest/installation/installing-binary.html

# Single User Installation

To explicitly select a single-user installation on your system:

```console
$ bash <(curl -L https://nixos.org/nix/install) --no-daemon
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
