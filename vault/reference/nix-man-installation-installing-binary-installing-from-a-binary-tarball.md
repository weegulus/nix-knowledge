---
source: cairns/nix-man-installation-installing-binary-installing-from-a-binary-tarball.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-installation-installing-binary-installing-from-a-binary-tarball

> nix 2.35.6+jobserver (live) manual, installation/installing-binary.md: Installing from a binary tarball -- You can also download a binary tarball that contains Nix and all its dependencies: - Choose a version and system type - Download and unpack the tarball - Run...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/installation/installing-binary.md`
url: https://nix.dev/manual/nix/latest/installation/installing-binary.html

# Installing from a binary tarball

You can also download a binary tarball that contains Nix and all its dependencies:
- Choose a [version](https://releases.nixos.org/?prefix=nix/) and [system type](../development/building.md#platforms)
- Download and unpack the tarball
- Run the installer

> **Example**
>
> ```console
> $ pushd $(mktemp -d)
> $ export VERSION=2.19.2
> $ export SYSTEM=x86_64-linux
> $ curl -LO https://releases.nixos.org/nix/nix-$VERSION/nix-$VERSION-$SYSTEM.tar.xz
> $ tar xfj nix-$VERSION-$SYSTEM.tar.xz
> $ cd nix-$VERSION-$SYSTEM
> $ ./install
> $ popd
> ```

The installer can be customised with the environment variables declared in the file named `install-multi-user`.

## Related cairns

- [[nix-reference]]
