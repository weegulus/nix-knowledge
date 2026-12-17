---
source: cairns/nixos-man-configuration-user-mgmt-restrict-usage-time.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-user-mgmt-restrict-usage-time

> NixOS manual, configuration/user-mgmt.chapter.md: Restrict usage time -- Timekpr-nExT is a screen time managing application that helps optimizing time spent at computer for your subordinates, children or even for yourself.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/user-mgmt.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-restrict-usage-time

## Restrict usage time {#sec-restrict-usage-time}

[Timekpr-nExT](https://mjasnik.gitlab.io/timekpr-next/) is a screen time managing application that helps optimizing time spent at computer for your subordinates, children or even for yourself.

You can enable it via:

```nix
{ services.timekpr.enable = true; }
```

This will install the `timekpr` package and start the `timekpr` service.
You can then use the `timekpra` application to configure time limits for users.

## Related cairns

- [[nix-reference]]
