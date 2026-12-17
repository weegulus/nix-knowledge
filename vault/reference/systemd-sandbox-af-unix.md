---
source: cairns/systemd-sandbox-af-unix.md
tags: [systemd, sandbox, seccomp, RestrictAddressFamilies, AF_UNIX, DynamicUser, ExecStartPre, preStart, nixos, hardening]
type: reference
status: migrated
verified: 2026-09-04
---

# systemd-sandbox-af-unix

> A hardened systemd unit's RestrictAddressFamilies allowlist usually omits AF_UNIX, so any preStart helper that talks to a local daemon over a unix socket blocks until start-pre times out; prefix the ExecStartPre with "+" to run it outside the sandbox.

Measured 2026-09-04 on NixOS with a hardened nixpkgs service module (`example.service` below) and a `preStart` helper that waits on a local daemon's unix socket. The unit timed out at 90s and looped. The socket permissions and the helper command were ruled out as causes. `systemctl show -p RestrictAddressFamilies` returned `AF_INET AF_INET6 AF_NETLINK`. The `"+"` exemption was read from `man systemd.exec`.

## The symptom

The journal shows `example.service: start-pre operation timed out. Terminating.`, then `Control process exited, code=killed, status=15/TERM`, then `Failed with result 'timeout'`.

`systemctl status` shows the unit wedged in `activating (start-pre)` with the helper still running as a child process. It loops forever because `Restart=always` restarts the unit and start-pre hangs again.

## What it is not

Two things look guilty and are not. Check them anyway so you stop chasing them: the daemon's socket file permissions (a world-writable socket is fine), and the helper command run as an ordinary user (it exits 0 instantly).

## The mechanism

Hardened nixpkgs service modules ship a full hardening block. The relevant line is a `RestrictAddressFamilies` list of `AF_NETLINK`, `AF_INET` and `AF_INET6`, with `AF_PACKET` added only when the module is told it needs it.

There is no `AF_UNIX`. A local daemon's control API is often a unix socket, so a helper that talks to it needs `AF_UNIX`.

`RestrictAddressFamilies` is a seccomp filter, so the `socket(AF_UNIX, ...)` call fails inside the sandbox. A helper like that may not error out on it, it blocks, so systemd kills it at `TimeoutStartUSec`.

NixOS turns `preStart` into an `ExecStartPre` entry, which runs under the same `serviceConfig` sandbox as `ExecStart`. That is easy to miss: the pre-start helper is not exempt just because it is a helper.

## The fix

`man systemd.exec`, under `RestrictAddressFamilies=`:

```
	 By default, no restrictions apply, all address families are accessible
	 to processes. If assigned the empty string, any previous address  fam-
	 ily  restriction changes are undone. This setting does not affect com-
	 mands prefixed with "+".
```

So a `"+"` prefixed `ExecStartPre` runs outside it. In the module's `serviceConfig`, set `ExecStartPre = [ "+<path to helper> <args>" ];` with a comment saying that `+` escapes the sandbox because the socket is unreachable without `AF_UNIX`.

It merges rather than conflicts. `nixos/lib/systemd-unit-options.nix` sets `serviceConfig.ExecStartPre = [ jobScripts ];` from `preStart`, so it is a list and both entries concatenate: the module's own pre-start script first, then the `+`-prefixed entry. Order between them does not matter when the module's own preStart needs no network, since both finish before `ExecStart`.

## The limits of "+"

`man systemd.service` on the prefix table:

```
"+"  ... privilege restrictions configured with User=, Group=, Capability-
     BoundingSet= or the various file system namespacing options (such as
     PrivateDevices=, PrivateTmp=) are not applied ... However, note that
     this will not bypass options that apply to the whole control group,
     such as DevicePolicy=
```

So it lifts User/Group/caps/namespacing/seccomp, but not cgroup-level properties. If the setting in the way is `DevicePolicy` or a resource-control setting, `+` will not help.

nixpkgs uses this pattern itself: `nixos/modules/services/web-apps/haven.nix` has `ExecStartPre = "+${pkgs.coreutils}/bin/ln -sfT ..."`. A `"-+..."` prefix combination (ignore failure, run unsandboxed) is also used in the wild for a `systemctl kill` call.

## Copying from an unhardened unit

A pattern that works in a bare unit (no `DynamicUser`, no hardening block) can hang in a hardened one. Before reusing a working `ExecStartPre`, diff the two units' `serviceConfig`.

## Alternatives when "+" is not available

Considered and rejected, recorded so they are not re-derived:

- **Separate unhardened oneshot unit** doing the wait, with the real service ordered after it. Works, costs an extra unit.
- **Add `AF_UNIX` to the list.** `RestrictAddressFamilies` replaces rather than merges, so the whole list gets restated, and it weakens the sandbox for the main process too.
- **Nothing.** `Restart=always` with `RestartSec=10` never trips `StartLimitBurst=10` in a 5s window, so it retries until the condition holds. Free, but the service is down for the whole window.

## Related cairns

- [[nixos-coredump-handling]]
