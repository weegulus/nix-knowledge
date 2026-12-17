---
source: cairns/nix-man-command-ref-files-profiles-user-profile-link.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-files-profiles-user-profile-link

> nix 2.35.6+jobserver (live) manual, command-ref/files/profiles.md: User profile link -- A symbolic link to the user's current profile: - `~/.nix-profile` - `$XDG_STATE_HOME/nix/profile` if [`use-xdg-base-directories`] is set to `true`.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/files/profiles.md`
url: https://nix.dev/manual/nix/latest/command-ref/files/profiles.html

## User profile link

A symbolic link to the user's current profile:

- `~/.nix-profile`
- `$XDG_STATE_HOME/nix/profile` if [`use-xdg-base-directories`] is set to `true`.

By default, this symlink points to:

- `$XDG_STATE_HOME/nix/profiles/profile` for regular users
- `$NIX_STATE_DIR/profiles/per-user/root/profile` for `root`

The `PATH` environment variable should include `/bin` subdirectory of the profile link (e.g. `~/.nix-profile/bin`) for the user environment to be visible to the user.
The [installer](https://nix.dev/manual/nix/latest/installation/installing-binary.html) sets this up by default, unless you enable [`use-xdg-base-directories`].

[`nix-env`]: https://nix.dev/manual/nix/latest/command-ref/nix-env.html
[`nix profile`]: https://nix.dev/manual/nix/latest/command-ref/new-cli/nix3-profile.html
[`use-xdg-base-directories`]: https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-use-xdg-base-directories

## Related cairns

- [[nix-reference]]
