+++
name = "nix-setting-allow-dirty"
description = "nix.conf setting allow-dirty -- Whether to allow dirty Git/Mercurial trees."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-allow-dirty"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: allow-dirty

`allow-dirty = ...` in nix.conf, `--allow-dirty` / `--option allow-dirty ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `true` |  |
| nix 2.36.0 | yes | `true` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `true` |  |
| lix 2.95.4 | yes | `true` |  |
| lix 2.96.0 | yes | `true` |  |
| manix 2.37.0pre-5cc4538 | yes | `true` |  |
| nixdram 2.36.0-4 | yes | `true` |  |
| nixsuper 2.35.0pre-b327961 | yes | `true` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Whether to allow dirty Git/Mercurial trees.
