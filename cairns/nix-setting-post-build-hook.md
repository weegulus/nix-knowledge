+++
name = "nix-setting-post-build-hook"
description = "nix.conf setting post-build-hook -- Optional."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-post-build-hook"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: post-build-hook

`post-build-hook = ...` in nix.conf, `--post-build-hook` / `--option post-build-hook ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `""` |  |
| nix 2.36.0 | yes | `""` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `""` |  |
| lix 2.95.4 | yes | `""` |  |
| lix 2.96.0 | yes | `""` |  |
| manix 2.37.0pre-5cc4538 | yes | `""` |  |
| nixdram 2.36.0-4 | yes | `""` |  |
| nixsuper 2.35.0pre-b327961 | yes | `""` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Optional. The path to a program to execute after each build.

This option is only settable in the global `nix.conf`, or on the
command line by trusted users.

When using the nix-daemon, the daemon executes the hook as `root`.
If the nix-daemon is not involved, the hook runs as the user
executing the nix-build.

  - The hook executes after an evaluation-time build.

  - The hook does not execute on substituted paths.

  - The hook's output always goes to the user's terminal.

  - If the hook fails, the build succeeds but no further builds
    execute.

  - The hook executes synchronously, and blocks other builds from
    progressing while it runs.

The program executes with no arguments. The program's environment
contains the following environment variables:

  - `DRV_PATH`
    The derivation for the built paths.

    Example:
    `/nix/store/5nihn1a7pa8b25l9zafqaqibznlvvp3f-bash-4.4-p23.drv`

  - `OUT_PATHS`
    Output paths of the built derivation, separated by a space
    character.

    Example:
    `/nix/store/l88brggg9hpy96ijds34dlq4n8fan63g-bash-4.4-p23-dev
    /nix/store/vch71bhyi5akr5zs40k8h2wqxx69j80l-bash-4.4-p23-doc
    /nix/store/c5cxjywi66iwn9dcx5yvwjkvl559ay6p-bash-4.4-p23-info
    /nix/store/scz72lskj03ihkcn42ias5mlp4i4gr1k-bash-4.4-p23-man
    /nix/store/a724znygmd1cac856j3gfsyvih3lw07j-bash-4.4-p23`.

## doc (lix 2.95.4, lix 2.96.0)

Optional. The path to a program to execute after each build.

This option is only settable in the global `nix.conf`, or on the
command line by trusted users.

When using the nix-daemon, the daemon executes the hook as `root`.
If the nix-daemon is not involved, the hook runs as the user
executing the nix-build.

  - The hook executes after an evaluation-time build.

  - The hook does not execute on substituted paths.

  - The hook's output always goes to the user's terminal.

  - If the hook fails, the build succeeds but no further builds
    execute.

  - The hook executes synchronously, and blocks other builds from
    progressing while it runs.

The program executes with no arguments. The program's environment
contains the following environment variables:

  - `DRV_PATH`
    The derivation for the built paths.

    Example:
    `/nix/store/5nihn1a7pa8b25l9zafqaqibznlvvp3f-bash-4.4-p23.drv`

  - `OUT_PATHS`
    Output paths of the built derivation, separated by a space
    character.

    Example:
    `/nix/store/zf5lbh336mnzf1nlswdn11g4n2m8zh3g-bash-4.4-p23-dev
    /nix/store/rjxwxwv1fpn9wa2x5ssk5phzwlcv4mna-bash-4.4-p23-doc
    /nix/store/6bqvbzjkcp9695dq0dpl5y43nvy37pq1-bash-4.4-p23-info
    /nix/store/r7fng3kk3vlpdlh2idnrbn37vh4imlj2-bash-4.4-p23-man
    /nix/store/xfghy8ixrhz3kyy6p724iv3cxji088dx-bash-4.4-p23`.
