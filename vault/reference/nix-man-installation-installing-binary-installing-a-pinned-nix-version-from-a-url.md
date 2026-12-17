---
source: cairns/nix-man-installation-installing-binary-installing-a-pinned-nix-version-from-a-url.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-installation-installing-binary-installing-a-pinned-nix-version-from-a-url

> nix 2.35.6+jobserver (live) manual, installation/installing-binary.md: Installing a pinned Nix version from a URL -- Version-specific installation URLs for all Nix versions since 1.11.16 can be found at releases.nixos.org.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/installation/installing-binary.md`
url: https://nix.dev/manual/nix/latest/installation/installing-binary.html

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
