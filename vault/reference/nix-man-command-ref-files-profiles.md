---
source: cairns/nix-man-command-ref-files-profiles.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-files-profiles

> nix 2.35.6+jobserver (live) manual, command-ref/files/profiles.md: Profiles -- A directory that contains links to profiles managed by [`nix-env`] and [`nix profile`]: - `$XDG_STATE_HOME/nix/profiles` for regular users - `$NIX_STATE_DIR/...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/files/profiles.md`
url: https://nix.dev/manual/nix/latest/command-ref/files/profiles.html

## Profiles

A directory that contains links to profiles managed by [`nix-env`] and [`nix profile`]:

- `$XDG_STATE_HOME/nix/profiles` for regular users
- `$NIX_STATE_DIR/profiles/per-user/root` if the user is `root`

A profile is a directory of symlinks to files in the Nix store.

## Related cairns

- [[nix-reference]]
