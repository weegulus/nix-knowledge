---
source: cairns/manix-man-installation-shell-installer-installing-a-pinned-nix-version-from-a-url.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-installation-shell-installer-installing-a-pinned-nix-version-from-a-url

> manix 2.37.0pre-5cc4538 manual, installation/shell-installer.md: Installing a pinned Nix version from a URL -- Version-specific installation URLs for all Nix versions since 1.11.16 can be found at releases.nixos.org.

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/installation/shell-installer.md`

# Installing a pinned Nix version from a URL

Version-specific installation URLs for all Nix versions since 1.11.16 can be found at [releases.nixos.org](https://releases.nixos.org/?prefix=nix/).
The directory for each version contains the corresponding SHA-256 hash.

All installation scripts are invoked the same way:

```console
$ export VERSION=2.19.2 
$ curl -L https://releases.nixos.org/nix/nix-$VERSION/install | sh
```

## Related cairns

- [[nix-reference]]
