---
source: cairns/nh-os-test-writes-no-profile.md
tags: [nix, nixos, nh, gcroot, generations, rebuild, test]
type: reference
status: migrated
verified: 2026-08-22
---

# nh-os-test-writes-no-profile

> `nh os test` activates a NixOS build but writes no system profile generation, so a reboot loses it and the build is rooted only by /run/current-system on tmpfs.

Measured 2026-08-22 with `nh`: `nh os test` activates the new configuration but writes **no system profile generation**. `nh os switch` creates the generation and activates it, `nh os boot` sets it for the next boot, `nh os build` only builds.

## What a test activation leaves behind

After a successful `nh os test`, before any switch, three different system paths exist:

- `/run/current-system` points at the new build, and the new package is in its closure.
- `/run/booted-system` points at the system the machine booted from.
- `/nix/var/nix/profiles/system` still points at the old generation, and the new package is not in its closure.

The configuration is live and the package works, but the system profile, which is what boots and what holds the GC root, knows nothing about it.

Two consequences, and the second is the expensive one:

1. **A reboot silently reverts everything.** Boot follows the profile, so new packages and new home files disappear with no error or warning.
2. **The build is rooted only by `/run/current-system`.** That is a real GC root (visible in `nix-store --gc --print-roots`), but `/run` is tmpfs. After a reboot the root is gone, the build becomes garbage, and the next garbage collection deletes it. For an expensive source build that means recompiling from zero.

## The rule

A test activation answers "does this build and activate". Anything meant to survive a reboot, such as a new package or a new module, needs a switch (or boot) that writes a generation.

## How to check

```
nix-store -q --requisites /nix/var/nix/profiles/system | grep -c '<pname>'
```

Zero means the package is not in the booting generation, no matter what `/run/current-system` says.

## Related cairns

- [[nix-add-fixed-has-no-gcroot]]
