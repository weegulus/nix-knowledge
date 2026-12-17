---
source: cairns/nixpkgs-man-build-helpers-special-fakenss-using-fakenss-with-an-override-to-add-extra-lines.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-special-fakenss-using-fakenss-with-an-override-to-add-extra-lines

> nixpkgs manual, build-helpers/special/fakenss.section.md: Using `fakeNss` with an override to add extra lines -- The following code uses `override` to add extra lines to `/etc/passwd` and `/etc/group` to create another user and group entry.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/fakenss.section.md`

# Using `fakeNss` with an override to add extra lines

The following code uses `override` to add extra lines to `/etc/passwd` and `/etc/group` to create another user and group entry.

```nix
{ fakeNss }:
fakeNss.override {
  extraPasswdLines = [ "newuser:x:9001:9001:new user:/var/empty:/bin/sh" ];
  extraGroupLines = [ "newuser:x:9001:" ];
}
```
:::

## Related cairns

- [[nix-reference]]
