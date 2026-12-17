---
source: cairns/nix-man-advanced-topics-distributed-builds-requirements.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-advanced-topics-distributed-builds-requirements

> nix 2.35.6+jobserver (live) manual, advanced-topics/distributed-builds.md: Requirements -- For a local machine to forward a build to a remote machine, the remote machine must: - Have Nix installed - Be running an SSH server, e.g.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/advanced-topics/distributed-builds.md`
url: https://nix.dev/manual/nix/latest/advanced-topics/distributed-builds.html

## Requirements

For a local machine to forward a build to a remote machine, the remote machine must:

- Have Nix installed
- Be running an SSH server, e.g. `sshd`
- Be accessible via SSH from the local machine over the network
- Have the local machine's public SSH key in `/etc/ssh/authorized_keys.d/<username>`
- Have the username of the SSH user in the `trusted-users` setting in `nix.conf`

## Related cairns

- [[nix-reference]]
