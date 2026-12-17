---
source: cairns/nix-man-installation-multi-user-setting-up-the-build-users.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-installation-multi-user-setting-up-the-build-users

> nix 2.35.6+jobserver (live) manual, installation/multi-user.md: Setting up the build users -- The *build users* are the special UIDs under which builds are performed.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/installation/multi-user.md`
url: https://nix.dev/manual/nix/latest/installation/multi-user.html

## Setting up the build users

The *build users* are the special UIDs under which builds are performed.
They should all be members of the *build users group* `nixbld`. This
group should have no other members. The build users should not be
members of any other group. On Linux, you can create the group and users
as follows:

```console
$ groupadd -r nixbld
$ for n in $(seq 1 10); do useradd -c "Nix build user $n" \
    -d /var/empty -g nixbld -G nixbld -M -N -r -s "$(which nologin)" \
    nixbld$n; done
```

This creates 10 build users. There can never be more concurrent builds
than the number of build users, so you may want to increase this if you
expect to do many builds at the same time.

## Related cairns

- [[nix-reference]]
