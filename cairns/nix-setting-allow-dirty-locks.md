+++
name = "nix-setting-allow-dirty-locks"
description = "nix.conf setting allow-dirty-locks -- Whether to allow dirty inputs (such as dirty Git workdirs) to be locked via their NAR hash."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-allow-dirty-locks"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: allow-dirty-locks

`allow-dirty-locks = ...` in nix.conf, `--allow-dirty-locks` / `--option allow-dirty-locks ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `false` | `flakes` |
| nix 2.36.0 | yes | `false` | `flakes` |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `false` | `flakes` |
| nixdram 2.36.0-4 | yes | `false` | `flakes` |
| nixsuper 2.35.0pre-b327961 | yes | `false` | `flakes` |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Whether to allow dirty inputs (such as dirty Git workdirs)
to be locked via their NAR hash. This is generally bad
practice since Nix has no way to obtain such inputs if they
are subsequently modified. Therefore lock files with dirty
locks should generally only be used for local testing, and
should not be pushed to other users.
