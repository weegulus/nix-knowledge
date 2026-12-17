---
source: cairns/nix-man-command-ref-nix-store-repair-path-description.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-store-repair-path-description

> nix 2.35.6+jobserver (live) manual, command-ref/nix-store/repair-path.md: Description -- The operation `--repair-path` attempts to “repair” the specified paths by redownloading them using the available substituters.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/repair-path.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/repair-path.html

# Description

The operation `--repair-path` attempts to “repair” the specified paths
by redownloading them using the available substituters. If no
substitutes are available, then repair is not possible.

> **Warning**
>
> During repair, there is a very small time window during which the old
> path (if it exists) is moved out of the way and replaced with the new
> path. If repair is interrupted in between, then the system may be left
> in a broken state (e.g., if the path contains a critical system
> component like the GNU C Library).

## Related cairns

- [[nix-reference]]
