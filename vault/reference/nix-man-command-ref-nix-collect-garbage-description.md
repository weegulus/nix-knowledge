---
source: cairns/nix-man-command-ref-nix-collect-garbage-description.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-collect-garbage-description

> nix 2.35.6+jobserver (live) manual, command-ref/nix-collect-garbage.md: Description -- The command `nix-collect-garbage` is mostly an alias of `nix-store --gc`.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-collect-garbage.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-collect-garbage.html

# Description

The command `nix-collect-garbage` is mostly an alias of [`nix-store --gc`](https://nix.dev/manual/nix/latest/command-ref/nix-store/gc.html).
That is, it deletes all unreachable [store objects] in the Nix store to clean up your system.

However, it provides two additional options,
[`--delete-old`](#opt-delete-old) and [`--delete-older-than`](#opt-delete-older-than),
which also delete old [profiles], allowing potentially more [store objects] to be deleted because profiles are also garbage collection roots.
These options are the equivalent of running
[`nix-env --delete-generations`](https://nix.dev/manual/nix/latest/command-ref/nix-env/delete-generations.html)
with various augments on multiple profiles,
prior to running `nix-collect-garbage` (or just `nix-store --gc`) without any flags.

> **Note**
>
> Deleting previous configurations makes rollbacks to them impossible.

These flags should be used with care, because they potentially delete generations of profiles used by other users on the system.

## Related cairns

- [[nix-reference]]
