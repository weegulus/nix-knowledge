---
source: cairns/installer-store-not-ram.md
tags: [nixos, install, nixos-install, nix-build, store, substituters, cachix, tmpfs, oom, installer]
type: reference
status: migrated
verified: 2026-08-15
---

# installer-store-not-ram

> During a NixOS install, build through nixos-install (--file/--attr or --flake), never with a bare nix-build: nixos-install passes --store $mountPoint so the closure lands on the target disks, while a nix-build in the installer builds into the live image's tmpfs and OOMs. Separately, nixos-install's only substituter is `auto?trusted=1`, so a private cache reaches it only via an explicit --option substituters.

Verified 2026-08-15 by reading the `nixos-install` script on a NixOS machine (nixos-install version not recorded): the `--file`/`--attr` branch (line 279 of that script) is `nix-build --out-link ... --store "$mountPoint" ... "$buildFile" -A "${attr:+$attr.}config.system.build.toplevel"`, and `sub="auto?trusted=1"` is set at line 246 and is the ONLY substituter it adds.

## The store rule

`nixos-install` builds **into the target filesystem**, not into the installer. Verified by reading it:

```bash
nix-build --out-link "$outLink" --store "$mountPoint" "${extraBuildFlags[@]}" \
    --extra-substituters "$sub" \
    "$buildFile" -A "${attr:+$attr.}config.system.build.toplevel" "${verbosity[@]}"
```

That is the `--file` / `--attr` branch. There is an equivalent `--flake` branch and a `<nixpkgs/nixos>` module branch; all three carry `--store "$mountPoint"`.

So the correct shape for a non-flake configuration is `nixos-install --root /mnt --file <file> --attr <attr-path-to-the-configuration>`.

**Note what it appends:** `-A "$attr.config.system.build.toplevel"`. You pass the attribute path to the *configuration*, not to the toplevel. For example `--attr nixosConfigurations.myhost` is right; `--attr nixosConfigurations.myhost.config.system.build.toplevel` would be wrong.

## The anti-pattern

Building first with `nix-build <file> -A <host>.config.system.build.toplevel` and then handing the result over with `nixos-install --system "$path"` skips `--store` entirely. The build lands in the **live image's store, which is a tmpfs sized from RAM**. A full desktop closure does not fit and the installer runs out of memory.

The tell is that the failure looks like a build failure, not a disk-layout failure, so it sends you off debugging the wrong thing.

## The substituter rule, which is separate and also bites

`nixos-install` sets exactly one substituter of its own:

```bash
sub="auto?trusted=1"
```

That is the local daemon store marked trusted -- it lets already-present paths be reused. **It adds no network cache.** So the installer knows whatever `nix.conf` in the live image knows, which is `cache.nixos.org` and nothing else.

Consequence: every package that only exists in a private or third-party cache (for example a Cachix cache) gets **compiled from source** on a machine whose entire job is to sit there for an hour.

The fix is to read the substituters and trusted public keys out of the host's own evaluated config and pass them explicitly: `--option substituters "<space-separated list>" --option trusted-public-keys "<space-separated list>"` on the `nixos-install` command line, next to `--root`, `--file` and `--attr`.

## Expectations about cache hits

Seeing 0 cache hits on a first run is not suspicious: a cache is empty until something pushes to it, and a substituter added today has nothing in it for a closure nobody has built. See [[cachix-measure-first]].

## Related cairns

- [[cachix-measure-first]]
