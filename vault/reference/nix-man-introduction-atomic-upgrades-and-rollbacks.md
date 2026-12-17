---
source: cairns/nix-man-introduction-atomic-upgrades-and-rollbacks.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-introduction-atomic-upgrades-and-rollbacks

> nix 2.35.6+jobserver (live) manual, introduction.md: Atomic upgrades and rollbacks -- Since package management operations never overwrite packages in the Nix store but just add new versions in different paths, they are _atomic_.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/introduction.md`
url: https://nix.dev/manual/nix/latest/introduction.html

## Atomic upgrades and rollbacks

Since package management operations never overwrite packages in the
Nix store but just add new versions in different paths, they are
_atomic_.  So during a package upgrade, there is no time window in
which the package has some files from the old version and some files
from the new version — which would be bad because a program might well
crash if it’s started during that period.

And since packages aren’t overwritten, the old versions are still
there after an upgrade.  This means that you can _roll back_ to the
old version:

```console
$ nix-env --upgrade --attr nixpkgs.some-package
$ nix-env --rollback
```

## Related cairns

- [[nix-reference]]
