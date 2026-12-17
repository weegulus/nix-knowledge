+++
name = "nix-setting-diff-hook"
description = "nix.conf setting diff-hook -- Absolute path to an executable capable of diffing build results."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-diff-hook"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: diff-hook

`diff-hook = ...` in nix.conf, `--diff-hook` / `--option diff-hook ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `null` |  |
| nix 2.36.0 | yes | `null` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `null` |  |
| lix 2.95.4 | yes | `null` |  |
| lix 2.96.0 | yes | `null` |  |
| manix 2.37.0pre-5cc4538 | yes | `null` |  |
| nixdram 2.36.0-4 | yes | `null` |  |
| nixsuper 2.35.0pre-b327961 | yes | `null` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Absolute path to an executable capable of diffing build
results. The hook is executed if `run-diff-hook` is true, and the
output of a build is known to not be the same. This program is not
executed to determine if two results are the same.

The diff hook is executed by the same user and group who ran the
build. However, the diff hook does not have write access to the
store path just built.

The diff hook program receives three parameters:

1.  A path to the previous build's results

2.  A path to the current build's results

3.  The path to the build's derivation

4.  The path to the build's scratch directory. This directory
    exists only if the build was run with `--keep-failed`.

The stderr and stdout output from the diff hook isn't displayed
to the user. Instead, it prints to the nix-daemon's log.

When using the Nix daemon, `diff-hook` must be set in the `nix.conf`
configuration file, and cannot be passed at the command line.

## doc (lix 2.95.4, lix 2.96.0)

Path to an executable capable of diffing build results. The hook is
executed if `run-diff-hook` is true, and the output of a build is
known to not be the same. This program is not executed to determine
if two results are the same.

The diff hook is executed by the same user and group who ran the
build. However, the diff hook does not have write access to the
store path just built.

The diff hook program receives three parameters:

1.  A path to the previous build's results

2.  A path to the current build's results

3.  The path to the build's derivation

4.  The path to the build's scratch directory. This directory will
    exist only if the build was run with `--keep-failed`.

The stderr and stdout output from the diff hook will not be
displayed to the user. Instead, it will print to the nix-daemon's
log.

When using the Nix daemon, `diff-hook` must be set in the `nix.conf`
configuration file, and cannot be passed at the command line.
