+++
name = "nix-setting-sandbox-dev-shm-size"
description = "nix.conf setting sandbox-dev-shm-size -- *Linux only* This option determines the maximum size of the `tmpfs` filesystem mounted on `/dev/shm` in Linux sandboxes."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-sandbox-dev-shm-size"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: sandbox-dev-shm-size

`sandbox-dev-shm-size = ...` in nix.conf, `--sandbox-dev-shm-size` / `--option sandbox-dev-shm-size ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `"50%"` |  |
| nix 2.36.0 | yes | `"50%"` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `"50%"` |  |
| lix 2.95.4 | yes | `"50%"` |  |
| lix 2.96.0 | yes | `"50%"` |  |
| manix 2.37.0pre-5cc4538 | yes | `"50%"` |  |
| nixdram 2.36.0-4 | yes | `"50%"` |  |
| nixsuper 2.35.0pre-b327961 | yes | `"50%"` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

*Linux only*

This option determines the maximum size of the `tmpfs` filesystem
mounted on `/dev/shm` in Linux sandboxes. For the format, see the
description of the `size` option of `tmpfs` in mount(8). The default
is `50%`.

## doc (lix 2.95.4, lix 2.96.0)

This option determines the maximum size of the `tmpfs` filesystem
mounted on `/dev/shm` in Linux sandboxes. For the format, see the
description of the `size` option of `tmpfs` in mount(8). The default
is `50%`.
