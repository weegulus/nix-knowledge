+++
name = "nix-setting-nix-shell-shebang-arguments-relative-to-script"
description = "nix.conf setting nix-shell-shebang-arguments-relative-to-script -- Before Nix 2.24, relative file path expressions in arguments in a `nix-shell` shebang were resolved relative to the working directory."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-nix-shell-shebang-arguments-relative-to-script"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: nix-shell-shebang-arguments-relative-to-script

`nix-shell-shebang-arguments-relative-to-script = ...` in nix.conf, `--nix-shell-shebang-arguments-relative-to-script` / `--option nix-shell-shebang-arguments-relative-to-script ...` on the command line.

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

Before Nix 2.24, relative file path expressions in arguments in a `nix-shell` shebang were resolved relative to the working directory.

Since Nix 2.24, `nix-shell` resolves these paths in a manner that is relative to the [base directory](https://nix.dev/manual/nix/latest/glossary.html#gloss-base-directory), defined as the script's directory.

You may set this to `false` to temporarily revert to the behavior of Nix 2.23 and older.

Using this setting is not recommended.
It will be deprecated and removed.
