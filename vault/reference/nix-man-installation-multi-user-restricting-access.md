---
source: cairns/nix-man-installation-multi-user-restricting-access.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-installation-multi-user-restricting-access

> nix 2.35.6+jobserver (live) manual, installation/multi-user.md: Restricting access -- To limit which users can perform Nix operations, you can use the permissions on the directory `/nix/var/nix/daemon-socket`.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/installation/multi-user.md`
url: https://nix.dev/manual/nix/latest/installation/multi-user.html

## Restricting access

To limit which users can perform Nix operations, you can use the
permissions on the directory `/nix/var/nix/daemon-socket`. For instance,
if you want to restrict the use of Nix to the members of a group called
`nix-users`, do

```console
$ chgrp nix-users /nix/var/nix/daemon-socket
$ chmod ug=rwx,o= /nix/var/nix/daemon-socket
```

This way, users who are not in the `nix-users` group cannot connect to
the Unix domain socket `/nix/var/nix/daemon-socket/socket`, so they
cannot perform Nix operations.

## Related cairns

- [[nix-reference]]
