+++
name = "nix-setting-nix-shell-always-looks-for-shell-nix"
description = "nix.conf setting nix-shell-always-looks-for-shell-nix -- Before Nix 2.24, `nix-shell` would only look at `shell.nix` if it was in the working directory - when no file was specified."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-nix-shell-always-looks-for-shell-nix"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: nix-shell-always-looks-for-shell-nix

`nix-shell-always-looks-for-shell-nix = ...` in nix.conf, `--nix-shell-always-looks-for-shell-nix` / `--option nix-shell-always-looks-for-shell-nix ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `true` |  |
| nix 2.36.0 | yes | `true` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `true` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `true` |  |
| nixdram 2.36.0-4 | yes | `true` |  |
| nixsuper 2.35.0pre-b327961 | yes | `true` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Before Nix 2.24, [`nix-shell`](https://nix.dev/manual/nix/latest/command-ref/nix-shell.html) would only look at `shell.nix` if it was in the working directory - when no file was specified.

Since Nix 2.24, `nix-shell` always looks for a `shell.nix`, whether that's in the working directory, or in a directory that was passed as an argument.

You may set this to `false` to temporarily revert to the behavior of Nix 2.23 and older.

Using this setting is not recommended.
It will be deprecated and removed.
