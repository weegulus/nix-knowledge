+++
name = "nix-setting-fsync-metadata"
description = "nix.conf setting fsync-metadata -- If set to `true`, changes to the Nix store metadata (in `/nix/var/nix/db`) are synchronously flushed to disk."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-fsync-metadata"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: fsync-metadata

`fsync-metadata = ...` in nix.conf, `--fsync-metadata` / `--option fsync-metadata ...` on the command line.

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

If set to `true`, changes to the Nix store metadata (in
`/nix/var/nix/db`) are synchronously flushed to disk. This improves
robustness in case of system crashes, but reduces performance. The
default is `true`.
