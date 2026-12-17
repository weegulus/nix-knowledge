+++
name = "nix-setting-nix-219-compat"
description = "nix.conf setting nix-219-compat -- If enabled, Nix will generate lock files that are compatible with Nix 2.19."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-nix-219-compat"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: nix-219-compat

`nix-219-compat = ...` in nix.conf, `--nix-219-compat` / `--option nix-219-compat ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (determinate 3.24.5-main.59ec5e4)

If enabled, Nix will generate lock files that are compatible with Nix 2.19.
In particular, Nix will use `git archive` rather than `libgit2` to copy Git inputs.
The resulting locks may not be compatible with Nix >= 2.20.
