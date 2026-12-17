+++
name = "nix-setting-warn-large-path-threshold"
description = "nix.conf setting warn-large-path-threshold -- Warn when copying a path larger than this number of bytes to the Nix store (as determined by its NAR serialisation)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-warn-large-path-threshold"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: warn-large-path-threshold

`warn-large-path-threshold = ...` in nix.conf, `--warn-large-path-threshold` / `--option warn-large-path-threshold ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `0` |  |
| nix 2.36.0 | yes | `0` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `0` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `0` |  |
| nixdram 2.36.0-4 | yes | `0` |  |
| nixsuper 2.35.0pre-b327961 | yes | `0` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Warn when copying a path larger than this number of bytes to the Nix store
(as determined by its NAR serialisation).
Default is 0, which disables the warning.
Set it to 1 to warn on all paths.
