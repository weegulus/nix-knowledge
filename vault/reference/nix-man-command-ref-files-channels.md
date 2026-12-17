---
source: cairns/nix-man-command-ref-files-channels.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-files-channels

> nix 2.35.6+jobserver (live) manual, command-ref/files/channels.md: Channels -- A directory containing symlinks to Nix channels, managed by [`nix-channel`]: - `$XDG_STATE_HOME/nix/profiles/channels` for regular users - `$NIX_STATE_DIR/pr...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/files/channels.md`
url: https://nix.dev/manual/nix/latest/command-ref/files/channels.html

## Channels

A directory containing symlinks to Nix channels, managed by [`nix-channel`]:

- `$XDG_STATE_HOME/nix/profiles/channels` for regular users
- `$NIX_STATE_DIR/profiles/per-user/root/channels` for `root`

[`nix-channel`] uses a [profile](https://nix.dev/manual/nix/latest/command-ref/files/profiles.html) to store channels.
This profile contains symlinks to the contents of those channels.

## Related cairns

- [[nix-reference]]
