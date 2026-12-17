---
source: cairns/nix-man-installation-index-single-user.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-installation-index-single-user

> nix 2.35.6+jobserver (live) manual, installation/index.md: Single-user -- Single-user is not supported on Mac.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/installation/index.md`
url: https://nix.dev/manual/nix/latest/installation/index.html

## Single-user

> Single-user is not supported on Mac.

> `warning: installing Nix as root is not supported by this script!`

This installation has less requirements than the multi-user install, however it
cannot offer equivalent sharing, isolation, or security.

This option is suitable for systems without systemd.

```console
$ curl -L https://nixos.org/nix/install | sh -s -- --no-daemon
```

## Related cairns

- [[nix-reference]]
