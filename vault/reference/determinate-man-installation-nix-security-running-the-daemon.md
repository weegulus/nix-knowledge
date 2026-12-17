---
source: cairns/determinate-man-installation-nix-security-running-the-daemon.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-installation-nix-security-running-the-daemon

> determinate 3.24.5-main.59ec5e4 manual, installation/nix-security.md: Running the daemon -- The Nix daemon should be started as follows (as `root`):

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/installation/nix-security.md`

### Running the daemon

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
