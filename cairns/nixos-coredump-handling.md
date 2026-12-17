+++
name = "nixos-coredump-handling"
description = "How systemd-coredump works on NixOS, the three real core_pattern states, why `systemd.coredump.enable = false` does not discard cores, and how to discard them via a sysctl or with Storage = none."
type = "reference"
tags = ["nixos", "systemd", "hardening", "coredump"]
related = []
status = "migrated"
verified = 2026-08-04
+++

Measured 2026-08-04: live `/proc/sys/kernel/core_pattern` on a system with `kernel.core_pattern` overridden to `|/bin/false` (socket still loaded, no cores stored), plus the nixpkgs coredump module source read at rev `241313f4`, which confirmed the module's `enable` default of true and both branch behaviors.

## What systemd-coredump is

When a process crashes, the kernel routes its core to whatever `kernel.core_pattern` points at. systemd-coredump is the handler that catches the core, stores it, logs metadata to the journal, and lets you pull a backtrace later with `coredumpctl` + gdb.

On NixOS it is controlled by the `systemd.coredump` module (`nixos/modules/system/boot/systemd/coredump.nix`):

- `systemd.coredump.enable` **defaults to `true`**: stock NixOS catches cores.
- **enable branch** (`mkIf cfg.enable`): pulls in `systemd-coredump.socket` + `systemd-coredump@.service`, writes `/etc/systemd/coredump.conf`, and installs `/etc/sysctl.d/50-coredump.conf` that sets `core_pattern` to **pipe into the systemd-coredump binary**. (The symlinkJoin/substitute dance in the module is only a fix for a path-length truncation bug, nixpkgs issue #213408.)
- **disable branch** (`mkIf (!cfg.enable)`): sets `boot.kernel.sysctl."kernel.core_pattern" = mkDefault "core"`.

## The three real states

1. **catch**: `systemd.coredump.enable = true` (default). core_pattern pipes to systemd-coredump. You get `coredumpctl`/gdb post-mortems.
2. **cwd file**: `systemd.coredump.enable = false`. core_pattern becomes `"core"`, so a crash writes a plain file literally named `core` in the process's working directory. It still writes memory to disk (NO privacy win) and has no coredumpctl indexing. Worst-of-both on a desktop.
3. **discard**: override the sysctl to `kernel.core_pattern = "|/bin/false"`. The kernel pipes the core to a program that does nothing, so it is thrown away. True "nothing hits disk".

**Gotcha: the `enable = false` toggle does NOT give you discard.** It gives state #2 (cwd `core` files). True discard means overriding the sysctl yourself, which is *stricter* than the toggle.

## Discarding via a sysctl

State #3 declared on purpose looks like this in a `boot.kernel.sysctl` block:

```nix
"kernel.core_pattern" = "|/bin/false";
```

It fits naturally next to other `fs.*` and `kernel.*` hardening sysctls such as `fs.suid_dumpable = 0`. The rationale: a core is a raw dump of process memory (passwords, keys, tokens, decrypted data), so discarding them keeps that memory from ever touching disk.

If `systemd.coredump.enable` is left at its default `true`, `systemd-coredump.socket` is still loaded and listening, and two things declare core_pattern: the enabled module (its `50-coredump.conf` pipe) and the sysctl override. **The override wins at runtime**, confirmed live: `/proc/sys/kernel/core_pattern` reads `|/bin/false` and no cores are stored. The systemd-coredump apparatus is loaded but inert; the kernel never feeds it. (Why the override wins is sysctl.d file ordering; that was not dissected, but the live result is confirmed.)

That redundancy is harmless. For a clean config, also setting `systemd.coredump.enable = false` stops building the dead socket, service and user plus `50-coredump.conf`; the sysctl override would still beat that branch's `"core"` mkDefault.

## Pros and cons

**discard (`|/bin/false`):**
- + privacy/security: no memory snapshot ever hits disk
- + no disk churn from crash-loops, no crash-time IO stall (a process dumping a multi-GB core *blocks while it writes*)
- + zero maintenance: nothing to rotate or clean
- - you get **nothing** on a crash: no coredumpctl, no gdb, no backtrace; intermittent crashes are the worst case; upstream bug reports get harder

**catch (systemd-coredump enabled):**
- + `coredumpctl` + gdb = real backtrace after the fact, even for non-reproducible crashes
- - all the privacy/disk/IO/maintenance pros above flip to cons; cores get big (systemd has default retention caps but the exact values were NOT verified)

**A practical middle play:** keep discard as the default, and when actively chasing a specific crash, flip core_pattern live for that session (`sysctl -w kernel.core_pattern=...`), catch the core, then let the declarative config snap it back to `|/bin/false` on the next activation or boot. Discard by default, cores on demand.

Whether to discard is a question of whether crashes are ever debugged. If yes, keep it enabled. If no, discard is a legitimate privacy and disk win with basically no cost. Disabling the module "because everyone does" is mostly cargo-cult.

## Storage = none, and /bin/false does not exist on NixOS

Checked 2026-11-11:

- `/bin/false` does NOT exist on NixOS (`ls /bin` holds only `sh`). The `|/bin/false` pattern discarded cores only because the kernel's exec of the pipe helper failed. It works, by accident.
- An alternative is `systemd.coredump.settings.Coredump.Storage = "none"` instead of a real `|${coreutils}/bin/false`: crashes get a journal entry and backtrace, and no core is kept. With the `core_pattern` sysctl removed, `50-coredump.conf` pipes to systemd-coredump again.
- `50-coredump.conf` also sets `fs.suid_dumpable=2`, but `60-nixos.conf` sorts later and sets 0, so setuid crashes still never dump (the `/etc/sysctl.d` listing and live `/proc/sys/fs/suid_dumpable` = 0 were read 2026-11-11).
