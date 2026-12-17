+++
name = "nix-setting-require-drop-supplementary-groups"
description = "nix.conf setting require-drop-supplementary-groups -- Following the principle of least privilege, Nix attempts to drop supplementary groups when building with sandboxing."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-require-drop-supplementary-groups"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: require-drop-supplementary-groups

`require-drop-supplementary-groups = ...` in nix.conf, `--require-drop-supplementary-groups` / `--option require-drop-supplementary-groups ...` on the command line.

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

Following the principle of least privilege,
Nix attempts to drop supplementary groups when building with sandboxing.

However this can fail under some circumstances.
For example, if the user lacks the `CAP_SETGID` capability.
Search `setgroups(2)` for `EPERM` to find more detailed information on this.

If you encounter such a failure, setting this option to `false` enables you to ignore it and continue.
But before doing so, you should consider the security implications carefully.
Not dropping supplementary groups means the build sandbox is less restricted than intended.

This option defaults to `true` when the user is root
(since `root` usually has permissions to call setgroups)
and `false` otherwise.

## doc (lix 2.95.4, lix 2.96.0)

Following the principle of least privilege,
Lix will attempt to drop supplementary groups when building with sandboxing.

However this can fail under some circumstances.
For example, if the user lacks the `CAP_SETGID` capability.
Search `setgroups(2)` for `EPERM` to find more detailed information on this.

If you encounter such a failure, setting this option to `false` will let you ignore it and continue.
But before doing so, you should consider the security implications carefully.
Not dropping supplementary groups means the build sandbox will be less restricted than intended.
