---
source: cairns/nix-man-store-store-object-content-address-git-method-git.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-store-object-content-address-git-method-git

> nix 2.35.6+jobserver (live) manual, store/store-object/content-address.md: Git { #method-git } -- Warning This method is part of the [`git-hashing`][xp-feature-git-hashing] experimental feature.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/store-object/content-address.md`
url: https://nix.dev/manual/nix/latest/store/store-object/content-address.html

### Git { #method-git }

> **Warning**
>
> This method is part of the [`git-hashing`][xp-feature-git-hashing] experimental feature.

This uses the corresponding [Git](../file-system-object/content-address.md#git) method of file system object content addressing.

References are not supported.

Only SHA-1 is supported at this time.
If [SHA-256-based Git](https://git-scm.com/docs/hash-function-transition)
becomes more widespread, this restriction will be revisited.

[fso-ca]: ../file-system-object/content-address.md
[sp-spec]: https://nix.dev/manual/nix/latest/protocols/store-path.html
[xp-feature-git-hashing]: https://nix.dev/manual/nix/latest/development/experimental-features.html#xp-feature-git-hashing

## Related cairns

- [[nix-reference]]
