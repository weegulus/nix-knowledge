+++
name = "nix-setting-use-xdg-base-directories"
description = "nix.conf setting use-xdg-base-directories -- If set to `true`, Nix conforms to the [XDG Base Directory Specification] for files in `$HOME`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-use-xdg-base-directories"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: use-xdg-base-directories

`use-xdg-base-directories = ...` in nix.conf, `--use-xdg-base-directories` / `--option use-xdg-base-directories ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `false` |  |
| nix 2.36.0 | yes | `false` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | yes | `false` |  |
| lix 2.96.0 | yes | `false` |  |
| manix 2.37.0pre-5cc4538 | yes | `false` |  |
| nixdram 2.36.0-4 | yes | `false` |  |
| nixsuper 2.35.0pre-b327961 | yes | `false` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

If set to `true`, Nix conforms to the [XDG Base Directory Specification] for files in `$HOME`.
The environment variables used to implement this are documented in the [Environment Variables section](https://nix.dev/manual/nix/latest/command-ref/env-common.html).

[XDG Base Directory Specification]: https://specifications.freedesktop.org/basedir-spec/basedir-spec-latest.html

> **Warning**
> This changes the location of some well-known symlinks that Nix creates, which might break tools that rely on the old, non-XDG-conformant locations.

In particular, the following locations change:

| Old               | New                            |
|-------------------|--------------------------------|
| `~/.nix-profile`  | `$XDG_STATE_HOME/nix/profile`  |
| `~/.nix-defexpr`  | `$XDG_STATE_HOME/nix/defexpr`  |
| `~/.nix-channels` | `$XDG_STATE_HOME/nix/channels` |

If you already have Nix installed and are using [profiles](https://nix.dev/manual/nix/latest/package-management/profiles.html) or [channels](https://nix.dev/manual/nix/latest/command-ref/nix-channel.html), you should migrate manually when you enable this option.
If `$XDG_STATE_HOME` is not set, use `$HOME/.local/state/nix` instead of `$XDG_STATE_HOME/nix`.
This can be achieved with the following shell commands:

```sh
nix_state_home=${XDG_STATE_HOME-$HOME/.local/state}/nix
mkdir -p $nix_state_home
mv $HOME/.nix-profile $nix_state_home/profile
mv $HOME/.nix-defexpr $nix_state_home/defexpr
mv $HOME/.nix-channels $nix_state_home/channels
```

## doc (lix 2.95.4, lix 2.96.0)

If set to `true`, Lix will conform to the [XDG Base Directory Specification] for files in `$HOME`.
The environment variables used to implement this are documented in the [Environment Variables section](https://docs.lix.systems/manual/lix/stable/command-ref/env-common.html).

[XDG Base Directory Specification]: https://specifications.freedesktop.org/basedir-spec/basedir-spec-latest.html

> **Warning**
> This changes the location of some well-known symlinks that Lix creates, which might break tools that rely on the old, non-XDG-conformant locations.

In particular, the following locations change:

| Old               | New                            |
|-------------------|--------------------------------|
| `~/.nix-profile`  | `$XDG_STATE_HOME/nix/profile`  |
| `~/.nix-defexpr`  | `$XDG_STATE_HOME/nix/defexpr`  |
| `~/.nix-channels` | `$XDG_STATE_HOME/nix/channels` |

If you already have Lix installed and are using [profiles](https://docs.lix.systems/manual/lix/stable/package-management/profiles.html) or [channels](https://docs.lix.systems/manual/lix/stable/command-ref/nix-channel.html), you should migrate manually when you enable this option.
If `$XDG_STATE_HOME` is not set, use `$HOME/.local/state/nix` instead of `$XDG_STATE_HOME/nix`.
This can be achieved with the following shell commands:

```sh
nix_state_home=${XDG_STATE_HOME-$HOME/.local/state}/nix
mkdir -p $nix_state_home
mv $HOME/.nix-profile $nix_state_home/profile
mv $HOME/.nix-defexpr $nix_state_home/defexpr
mv $HOME/.nix-channels $nix_state_home/channels
```
