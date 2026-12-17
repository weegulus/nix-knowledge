---
source: cairns/nix-man-installation-upgrading-linux-multi-user.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-installation-upgrading-linux-multi-user

> nix 2.35.6+jobserver (live) manual, installation/upgrading.md: Linux multi-user --

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/installation/upgrading.md`
url: https://nix.dev/manual/nix/latest/installation/upgrading.html

## Linux multi-user

```console
$ sudo su
# nix-env --install --file '<nixpkgs>' --attr nix cacert -I nixpkgs=channel:nixpkgs-unstable
# systemctl daemon-reload
# systemctl restart nix-daemon
```

## Related cairns

- [[nix-reference]]
