---
source: cairns/udev-uaccess-not-plugdev.md
tags: [udev, uaccess, plugdev, hidraw, acl, nixos, permissions]
type: reference
status: migrated
verified: 2026-09-01
---

# udev-uaccess-not-plugdev

> udev TAG+="uaccess" grants the logged-in seat user a per-device POSIX ACL, so device-access GROUP= lines and matching extraGroups are dead weight. plugdev does not exist on NixOS at all.

Verified live on NixOS 2026-09-01: `getent group plugdev` (exit 2, absent), `getfacl` on a USB hidraw node, and `id` for the logged-in user.

## The rule

`TAG+="uaccess"` hands the device to whoever currently owns the seat, via a POSIX ACL that systemd-logind rewrites on every login or seat switch. It is not a group, not a mode, not an owner.

So on any device rule that already carries `uaccess`, a `GROUP="plugdev"` clause and the matching `users.users.<n>.extraGroups = [ "plugdev" ]` do nothing. They are leftovers from the pre-logind era, when Debian-style distros gated USB devices on group membership.

## The proof, not the argument

A USB hidraw node on a rule that carries `uaccess` was `crw-rw----+` owned by `root:root`. The trailing `+` means an ACL is present. `getfacl` showed `user::rw-`, an entry `user:<logged-in user>:rw-` (which `uaccess` put there), `group::---` (the group has no permissions at all), and `other::---`.

`group::---` is the whole argument. Even if `plugdev` had existed, and even if the user had been in it, the group bits are empty, so no group could ever have granted access to this node. The only thing that works is the ACL, and the only thing that creates the ACL is `uaccess`.

And the group never exists anyway:

```
$ getent group plugdev
$ echo $?
2
```

NixOS does not define `plugdev`. It is not in `users.groups`, nothing allocates it. A `GROUP="plugdev"` line in a udev rule against a nonexistent group is not an error: udev fails to resolve it and moves on silently. That silence is why this survives for years.

## Why it looks load-bearing

Device setup guides are commonly written for Debian or Arch and say to add yourself to `plugdev`. Copying that into a NixOS config produces something that works perfectly, because `uaccess` was doing the job the whole time. That is the worst outcome, since the useless half never announces itself. Verify before removing in the same way: `getfacl` the actual node and look at `group::`.

## Checking /etc on NixOS

`/etc/pam.d/*` are symlinks into the store. A `grep -r` over them returns nothing and looks like "that module is not wired". Dereference the links before searching, then search the targets. See [[empty-grep-is-not-absence]].

## Related cairns

- [[empty-grep-is-not-absence]]
