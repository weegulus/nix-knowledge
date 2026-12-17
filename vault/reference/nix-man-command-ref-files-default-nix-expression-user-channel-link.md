---
source: cairns/nix-man-command-ref-files-default-nix-expression-user-channel-link.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-files-default-nix-expression-user-channel-link

> nix 2.35.6+jobserver (live) manual, command-ref/files/default-nix-expression.md: User channel link -- A symlink that ensures that [`nix-env`] can find the current user's [channels]: - `~/.nix-defexpr/channels` - `$XDG_STATE_HOME/nix/defexpr/channels` if [`use...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/files/default-nix-expression.md`
url: https://nix.dev/manual/nix/latest/command-ref/files/default-nix-expression.html

## User channel link

A symlink that ensures that [`nix-env`] can find the current user's [channels]:

- `~/.nix-defexpr/channels`
- `$XDG_STATE_HOME/nix/defexpr/channels` if [`use-xdg-base-directories`] is set to `true`.

This symlink points to:

- `$XDG_STATE_HOME/nix/profiles/channels` for regular users
- `$NIX_STATE_DIR/profiles/per-user/root/channels` for `root`

In a multi-user installation, you may also have `~/.nix-defexpr/channels_root`, which links to the channels of the root user.

[`nix-channel`]: https://nix.dev/manual/nix/latest/command-ref/nix-channel.html
[`nix-env`]: https://nix.dev/manual/nix/latest/command-ref/nix-env.html
[`use-xdg-base-directories`]: https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-use-xdg-base-directories
[channels]: https://nix.dev/manual/nix/latest/command-ref/files/channels.html

## Related cairns

- [[nix-reference]]
