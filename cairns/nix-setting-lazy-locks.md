+++
name = "nix-setting-lazy-locks"
description = "nix.conf setting lazy-locks -- If enabled, Nix only includes NAR hashes in lock file entries if they're necessary to lock the input (i.e."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-lazy-locks"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: lazy-locks

`lazy-locks = ...` in nix.conf, `--lazy-locks` / `--option lazy-locks ...` on the command line.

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

If enabled, Nix only includes NAR hashes in lock file entries if they're necessary to lock the input (i.e. when there is no other attribute that allows the content to be verified, like a Git revision).
This is not backward compatible with older versions of Nix.
If disabled, lock file entries always contain a NAR hash.
