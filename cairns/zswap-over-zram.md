+++
name = "zswap-over-zram"
description = "A kernel that builds zswap in as default-on silently stacks it in front of zram; how to spot it, why zswap over a disk swap partition is the better design, and quirks of the nixpkgs boot.zswap module."
type = "reference"
tags = ["zswap", "zram", "swap", "memory", "kernel", "boot.zswap"]
related = []
status = "migrated"
verified = 2026-09-15
+++

## Zswap can be on without being configured

A NixOS system that declares only `zramSwap` can still have zswap running in front of it, because the kernel was built with it on by default:

```
/proc/config.gz   CONFIG_ZSWAP_DEFAULT_ON=y
                  CONFIG_ZSWAP_SHRINKER_DEFAULT_ON=y
```

Nothing in the NixOS config asks for zswap in that case. Every anonymous page is compressed by zswap (zstd) into a RAM pool, the dynamic shrinker evicts under reclaim, and the eviction target, the "disk" tier, is zram, which compresses it again.

**How to notice without reading the kernel config:** `/proc/swaps` and `zramctl` disagree. zswap holds the page in its own pool and only reserves the swap slot, so `/proc/swaps` counts the zram device as used by an amount well above zramctl's `DATA`, while zram never sees those bytes. `meminfo`'s `Zswap` and `Zswapped` and `vmstat`'s `zswpout`, `zswpin` and `zswpwb` confirm it directly. A large `zswpwb` means pages evicted from zswap into zram, which is the double-compression path.

## Reading the zswap counters

Measured 2026-09-15 on a quiet desktop session, as a labelled example only. What the counters taught:

- **Compression ratio is a workload property, not a vendor number.** Instagram's Django heap gets 5:1 in Chris Down's post; a desktop mix of browser and application memory got less than half that. Measure your own.
- **`reject_compress_poor` = 0 cuts against one argument for zswap**: that it detects incompressible pages and refuses them where zram "will happily store even 4KB pages that compress to 3.9KB". When nothing is rejected, that advantage is worth nothing on that workload. Not every benefit in an article applies to every workload.
- **`written_back_pages` should match `zswpwb`**, and it did.
- **The pool is not necessarily the constraint.** `max_pool_percent` is a ceiling (the kernel default is 20% of RAM) and the pool can sit far below it. Writebacks then come from the dynamic shrinker working under reclaim, tiering into RAM because RAM was the only tier it had, not from pool-full pressure.

**Still assumed:** zswap decompresses a page before writing it back, so zram receives it full-size and compresses from scratch. Supporting evidence: written-back pages in bytes exceeded zram's `DATA` (uncompressed size), so zram was clearly squeezing full-size pages itself. The writeback path was never read in the kernel source, so this is not confirmed.

## Chris Down's articles

- [In defence of swap: common misconceptions](https://chrisdown.name/2018/01/02/in-defence-of-swap.html) (2018-01-02)
- [Debunking zswap and zram myths](https://chrisdown.name/2026/03/24/zswap-vs-zram-when-to-use-what.html) (2026-03-24)

Summary of the second: "If in doubt, prefer to use zswap. Only use zram if you have a highly specific reason to."

- **"Do not run zram alongside disk swap wherever possible."** LRU inversion: zram fills with whatever was swapped first, usually cold init-time data, and permanently occupies the fast tier while the live working set spills to the slow one.
- **zram has no automatic eviction.** It hits its cap and stops accepting. zswap's shrinker walks the LRU as part of normal reclaim. The article cites Cloudflare (March 2026) seeing 20 to 30 minute brownouts on zram where the OOM killer never fired, because zram advertises capacity it cannot back and `should_reclaim_retry()` keeps returning true.
- **zram is not a write-reduction win.** Instagram measured zswap cutting disk writes up to 25% against having no swap at all, because without an anonymous tier the kernel evicts dirty file pages instead and those hit the SSD anyway.
- **swappiness 100 on SSD.** Anonymous and file reclaim cost the same there. Never 0 (special-cased since a 2012 patch); 1 is the floor.
- **Sizing: measure, no formula.** `atop` `SWAPSZ` over a week of real use.

The zswap-on-top-of-zram stacking case was not discussed in either article; that part was inferred from live counters.

### Sysctl defaults can come from the kernel

A downstream kernel can set `vm.swappiness = 100` and `vm.page-cluster = 0` as its own defaults, with nothing in the NixOS config or `/etc/sysctl.d/` setting them. `page-cluster = 0` disables swap readahead, a zram-shaped tweak because zram has no locality; whether it still wants to be 0 behind a real partition is unknown and untested. Mainline nixpkgs `linux_7_2` reads `vm.swappiness = 60` and `vm.page-cluster = 3` (read live 2026-10-21), so set them explicitly if specific values are wanted.

## The NixOS change

zswap over a real swap partition is `swapDevices` pointing at a partition, plus `boot.zswap.enable = true;` and `boot.zswap.maxPoolPercent = 25;`. `25` is the nixpkgs module default written out explicitly, because the kernel default is 20 and a visible number can be checked after boot. Reference the partition by label rather than by a device path, since device enumeration order can change across a reboot.

This needs a switch **and a reboot**. The sysfs path units write the runtime parameters on activation and switch-to-configuration does start new swap devices, but the `zswap.*` entries exist only on the kernel command line, which is boot-only. A test activation (`nh os test`) is wrong here, because it writes no system profile entry and the reboot would throw the change away (see [[nh-os-test-writes-no-profile]]).

## Three quirks in nixpkgs' boot.zswap module

All three looked like they might break the build and none did. Confirmed by reading `nixos/modules/system/boot/zswap.nix` and `nixos/modules/config/sysfs.nix`, then building the toplevel and reading the artifact back.

1. **`zswap.zpool` does not exist on a current kernel.** `/sys/module/zswap/parameters/` holds exactly `accept_threshold_percent, compressor, enabled, max_pool_percent, shrinker_enabled`. Chris Down confirms the zpool interface was removed upstream and zsmalloc is now the only allocator. The module still emits `zswap.zpool=zsmalloc` on the command line (a harmless unknown parameter) and still generates a `nixos-sysfs@sys-module-zswap-parameters-zpool.path.d` unit.
2. **That orphan sysfs unit cannot fail.** `boot.kernel.sysfs` is path-activated: `systemd.paths` with `PathExistsGlob`, and the service carries `AssertPathExistsGlob`. A missing attribute means the unit never triggers. No error, no degraded state.
3. **`boot.initrd.kernelModules = [ "zstd" "zsmalloc" ]` against builtins is a no-op.** Both are `filename: (builtin)` per `modinfo` on a kernel that builds them in, and the initrd derivation builds clean.

The module also ships the assertion that decides the question:

> "You cannot enable Zswap and Zram simultaneously as it leads to double compression and inefficient memory management."

## What to verify after the reboot

Check the command line carries all six `zswap.*` parameters, `/sys/module/zswap/parameters/max_pool_percent` reads 25 (not the 20 default, so the config took), `zramctl` returns empty and `/proc/swaps` shows only the real partition. That proves the config, not the behaviour: right after boot `Zswap: 0 kB` because nothing has needed to swap yet. A correct command line is not a working memory subsystem; the proof is `written_back_pages` climbing after a real session.

## On a kernel without the default-on build options (nixpkgs `linux_7_2`, 2026-10-21)

- **zswap works as configured.** `enabled` is `Y`, `shrinker_enabled` `Y`, `max_pool_percent` `25`. The config shows `ZSWAP=y`, `ZSWAP_COMPRESSOR_DEFAULT_ZSTD=y`, `ZSMALLOC=y` and `CRYPTO_ZSTD=y`, all built in, so the initrd entries stay a no-op. The nixpkgs `boot.zswap` module puts every `zswap.*` parameter on the command line, so a kernel without the `ZSWAP_DEFAULT_ON` and `ZSWAP_SHRINKER_DEFAULT_ON` build options behaves the same.
