---
source: cairns/nix-man-advanced-topics-distributed-builds.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-advanced-topics-distributed-builds

> nix 2.35.6+jobserver (live) manual, advanced-topics/distributed-builds.md: Remote Builds -- A local Nix installation can forward Nix builds to other machines, this allows multiple builds to be performed in parallel.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/advanced-topics/distributed-builds.md`
url: https://nix.dev/manual/nix/latest/advanced-topics/distributed-builds.html

# Remote Builds

A local Nix installation can forward Nix builds to other machines,
this allows multiple builds to be performed in parallel.

Remote builds also allow Nix to perform multi-platform builds in a
semi-transparent way. For example, if you perform a build for a
`x86_64-darwin` on an `i686-linux` machine, Nix can automatically
forward the build to a `x86_64-darwin` machine, if one is available.

## Related cairns

- [[nix-reference]]
