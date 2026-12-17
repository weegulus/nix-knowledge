+++
name = "nix-setting-nix-path"
description = "nix.conf setting nix-path -- List of search paths to use for lookup path resolution."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-nix-path"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: nix-path

`nix-path = ...` in nix.conf, `--nix-path` / `--option nix-path ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `(machine dependent)` |  |
| nix 2.36.0 | yes | `(machine dependent)` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `(machine dependent)` |  |
| lix 2.95.4 | yes | `["/nix/var/nix/profiles/per-user/root/channels"]` |  |
| lix 2.96.0 | yes | `["/nix/var/nix/profiles/per-user/root/channels"]` |  |
| manix 2.37.0pre-5cc4538 | yes | `(machine dependent)` |  |
| nixdram 2.36.0-4 | yes | `(machine dependent)` |  |
| nixsuper 2.35.0pre-b327961 | yes | `(machine dependent)` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

List of search paths to use for [lookup path](https://nix.dev/manual/nix/latest/language/constructs/lookup-path.html) resolution.
This setting determines the value of
[`builtins.nixPath`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-nixPath) and can be used with [`builtins.findFile`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-findFile).

- The configuration setting is overridden by the [`NIX_PATH`](https://nix.dev/manual/nix/latest/command-ref/env-common.html#env-NIX_PATH)
environment variable.
- `NIX_PATH` is overridden by [specifying the setting as the command line flag](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#command-line-flags) `--nix-path`.
- Any current value is extended by the [`-I` option](https://nix.dev/manual/nix/latest/command-ref/opt-common.html#opt-I) or `--extra-nix-path`.

If the respective paths are accessible, the default values are:

- `$HOME/.nix-defexpr/channels`

  The [user channel link](https://nix.dev/manual/nix/latest/command-ref/files/default-nix-expression.html#user-channel-link), pointing to the current state of [channels](https://nix.dev/manual/nix/latest/command-ref/files/channels.html) for the current user.

- `nixpkgs=$NIX_STATE_DIR/profiles/per-user/root/channels/nixpkgs`

  The current state of the `nixpkgs` channel for the `root` user.

- `$NIX_STATE_DIR/profiles/per-user/root/channels`

  The current state of all channels for the `root` user.

These files are set up by the [Nix installer](https://nix.dev/manual/nix/latest/installation/installing-binary.html).
See [`NIX_STATE_DIR`](https://nix.dev/manual/nix/latest/command-ref/env-common.html#env-NIX_STATE_DIR) for details on the environment variable.

> **Note**
>
> If [restricted evaluation](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-restrict-eval) is enabled, the default value is empty.
>
> If [pure evaluation](#conf-pure-eval) is enabled, `builtins.nixPath` *always* evaluates to the empty list `[ ]`.

## doc (determinate 3.24.5-main.59ec5e4)

List of search paths to use for [lookup path](@docroot@/language/constructs/lookup-path.md) resolution.
This setting determines the value of
[`builtins.nixPath`](@docroot@/language/builtins.md#builtins-nixPath) and can be used with [`builtins.findFile`](@docroot@/language/builtins.md#builtins-findFile).

- The configuration setting is overridden by the [`NIX_PATH`](@docroot@/command-ref/env-common.md#env-NIX_PATH)
environment variable.
- `NIX_PATH` is overridden by [specifying the setting as the command line flag](@docroot@/command-ref/conf-file.md#command-line-flags) `--nix-path`.
- Any current value is extended by the [`-I` option](@docroot@/command-ref/opt-common.md#opt-I) or `--extra-nix-path`.

If the respective paths are accessible, the default values are:

- `$HOME/.nix-defexpr/channels`

  The user channel link pointing to the current state of channels for the current user.

- `nixpkgs=$NIX_STATE_DIR/profiles/per-user/root/channels/nixpkgs`

  The current state of the `nixpkgs` channel for the `root` user.

- `$NIX_STATE_DIR/profiles/per-user/root/channels`

  The current state of all channels for the `root` user.

These files are set up by the Nix installer.
See [`NIX_STATE_DIR`](@docroot@/command-ref/env-common.md#env-NIX_STATE_DIR) for details on the environment variable.

> **Note**
>
> If [restricted evaluation](@docroot@/command-ref/conf-file.md#conf-restrict-eval) is enabled, the default value is empty.
>
> If [pure evaluation](#conf-pure-eval) is enabled, `builtins.nixPath` *always* evaluates to the empty list `[ ]`.

## doc (lix 2.95.4, lix 2.96.0)

List of directories to be searched for `<...>` file references

In particular, outside of [pure evaluation mode](#conf-pure-eval), this determines the value of
[`builtins.nixPath`](https://docs.lix.systems/manual/lix/stable/language/builtin-constants.html#builtins-nixPath).

## doc (manix 2.37.0pre-5cc4538)

List of search paths to use for [lookup path](https://nix.dev/manual/nix/latest/language/constructs/lookup-path.html) resolution.
This setting determines the value of
[`builtins.nixPath`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-nixPath) and can be used with [`builtins.findFile`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-findFile).

- The configuration setting is overridden by the [`NIX_PATH`](https://nix.dev/manual/nix/latest/command-ref/env-common.html#env-NIX_PATH)
environment variable.
- `NIX_PATH` is overridden by [specifying the setting as the command line flag](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#command-line-flags) `--nix-path`.
- Any current value is extended by the [`-I` option](https://nix.dev/manual/nix/latest/command-ref/opt-common.html#opt-I) or `--extra-nix-path`.

If the respective paths are accessible, the default values are:

- `$HOME/.nix-defexpr/channels`

  The [user channel link](https://nix.dev/manual/nix/latest/command-ref/files/default-nix-expression.html#user-channel-link), pointing to the current state of [channels](https://nix.dev/manual/nix/latest/command-ref/files/channels.html) for the current user.

- `nixpkgs=$NIX_STATE_DIR/profiles/per-user/root/channels/nixpkgs`

  The current state of the `nixpkgs` channel for the `root` user.

- `$NIX_STATE_DIR/profiles/per-user/root/channels`

  The current state of all channels for the `root` user.

For multi-user installations, the [shell installer](https://nix.dev/manual/nix/latest/installation/shell-installer.html) sets up root's `nixpkgs` channel by default.
With the [Nix Installer](https://nix.dev/manual/nix/latest/installation/index.html#multi-user), pass `--add-channel` to set it up.
See [`NIX_STATE_DIR`](https://nix.dev/manual/nix/latest/command-ref/env-common.html#env-NIX_STATE_DIR) for details on the environment variable.

> **Note**
>
> If [restricted evaluation](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-restrict-eval) is enabled, the default value is empty.
>
> If [pure evaluation](#conf-pure-eval) is enabled, `builtins.nixPath` *always* evaluates to the empty list `[ ]`.
