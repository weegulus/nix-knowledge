---
source: cairns/lix-man-installation-multi-user-build-users.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-installation-multi-user-build-users

> lix 2.96.0 manual, installation/multi-user.md: Build users -- The *build users* are the special UIDs under which builds are performed.

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/installation/multi-user.md`

## Build users

The *build users* are the special UIDs under which builds are performed.
A build user is selected for a build by looking in the group specified by [`build-users-group`](../command-ref/conf-file.md#conf-build-users-group), by default, `nixbld`, then a member of that group not currently executing a build is selected for the build.
The build users should not be members of any other group.

There can never be more concurrent builds than the number of build users, unless using [`auto-allocate-uids`](../command-ref/conf-file.md#conf-auto-allocate-uids) ([tracking issue][auto-allocate-uids-issue]).

[auto-allocate-uids-issue]: https://git.lix.systems/lix-project/lix/issues/387

If, for some reason, you need to create such users manually, the following command will create 10 build users on Linux:

```console
$ groupadd -r nixbld
$ for n in $(seq 1 10); do useradd -c "Nix build user $n" \
    -d /var/empty -g nixbld -G nixbld -M -N -r -s "$(which nologin)" \
    nixbld$n; done
```

## Related cairns

- [[nix-reference]]
