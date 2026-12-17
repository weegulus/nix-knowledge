---
source: cairns/nixos-man-administration-systemd-state-var-lib-systemd.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-administration-systemd-state-var-lib-systemd

> NixOS manual, administration/systemd-state.section.md: `/var/lib/systemd` -- Moreover, `systemd` expects its state directory — `/var/lib/systemd` — to persist, for: - {manpage}`systemd-random-seed(8)`, which loads a 256b “seed” into t...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/administration/systemd-state.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-var-systemd

## `/var/lib/systemd` {#sec-var-systemd}

Moreover, `systemd` expects its state directory — `/var/lib/systemd` — to persist, for:
- {manpage}`systemd-random-seed(8)`, which loads a 256b “seed” into the kernel's RNG
  at boot time, and saves a fresh one during shutdown;
- {manpage}`systemd.timer(5)` with `Persistent=yes`, which are then run after boot if
  the timer would have triggered during the time the system was shut down;
- {manpage}`systemd-coredump(8)` to store core dumps there by default;
  (see {manpage}`coredump.conf(5)`)
- {manpage}`systemd-timesyncd(8)`;
- {manpage}`systemd-backlight(8)` and {manpage}`systemd-rfkill(8)` persist hardware-related
  state;
- possibly other things, this list is not meant to be exhaustive.

In any case, making `/var/lib/systemd` persistent is recommended.

## Related cairns

- [[nix-reference]]
