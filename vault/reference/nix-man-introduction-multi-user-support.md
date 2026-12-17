---
source: cairns/nix-man-introduction-multi-user-support.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-introduction-multi-user-support

> nix 2.35.6+jobserver (live) manual, introduction.md: Multi-user support -- Nix has multi-user support.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/introduction.md`
url: https://nix.dev/manual/nix/latest/introduction.html

## Multi-user support

Nix has multi-user support.  This means that non-privileged users can
securely install software.  Each user can have a different _profile_,
a set of packages in the Nix store that appear in the user’s `PATH`.
If a user installs a package that another user has already installed
previously, the package won’t be built or downloaded a second time.
At the same time, it is not possible for one user to inject a Trojan
horse into a package that might be used by another user.

## Related cairns

- [[nix-reference]]
