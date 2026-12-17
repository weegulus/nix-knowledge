---
source: cairns/determinate-man-installation-nix-security-restricting-access.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-installation-nix-security-restricting-access

> determinate 3.24.5-main.59ec5e4 manual, installation/nix-security.md: Restricting access -- To limit which users can perform Nix operations, you can use the permissions on the directory `/nix/var/nix/daemon-socket`.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/installation/nix-security.md`

### Restricting access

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
