---
source: cairns/nix-man-installation-multi-user-running-the-daemon.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-installation-multi-user-running-the-daemon

> nix 2.35.6+jobserver (live) manual, installation/multi-user.md: Running the daemon -- The Nix daemon should be started as follows (as `root`):

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/installation/multi-user.md`
url: https://nix.dev/manual/nix/latest/installation/multi-user.html

## Running the daemon

The [Nix daemon](../command-ref/nix-daemon.md) should be started as
follows (as `root`):

```console
$ nix-daemon
```

You’ll want to put that line somewhere in your system’s boot scripts.

To let unprivileged users use the daemon, they should set the
[`NIX_REMOTE` environment variable](../command-ref/env-common.md) to
`daemon`. So you should put a line like

```console
export NIX_REMOTE=daemon
```

into the users’ login scripts.

## Related cairns

- [[nix-reference]]
