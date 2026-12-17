---
source: cairns/nixos-man-administration-systemd-state-var-log-journal-machine-id.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-administration-systemd-state-var-log-journal-machine-id

> NixOS manual, administration/systemd-state.section.md: `/var/log/journal/{machine-id}` -- Lastly, {manpage}`systemd-journald(8)` writes the system's journal in binary form to `/var/log/journal/{machine-id}`; if (locally) persisting the entire log...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/administration/systemd-state.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-var-journal

## `/var/log/journal/{machine-id}` {#sec-var-journal}

Lastly, {manpage}`systemd-journald(8)` writes the system's journal in binary
form to `/var/log/journal/{machine-id}`; if (locally) persisting the entire log
is desired, it is recommended to make all of `/var/log/journal` persistent.

If not, one can set `Storage=volatile` in {manpage}`journald.conf(5)`
([`services.journald.settings.Journal.Storage = "volatile";`](#opt-services.journald.settings.Journal)),
which disables journal persistence and causes it to be written to
`/run/log/journal`.

## Related cairns

- [[nix-reference]]
