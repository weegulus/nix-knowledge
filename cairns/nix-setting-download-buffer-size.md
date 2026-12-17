+++
name = "nix-setting-download-buffer-size"
description = "nix.conf setting download-buffer-size -- The size of Nix's internal download buffer in bytes during `curl` transfers."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-download-buffer-size"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: download-buffer-size

`download-buffer-size = ...` in nix.conf, `--download-buffer-size` / `--option download-buffer-size ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `1048576` |  |
| nix 2.36.0 | yes | `1048576` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `1048576` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `1048576` |  |
| nixdram 2.36.0-4 | yes | `1048576` |  |
| nixsuper 2.35.0pre-b327961 | yes | `1048576` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

The size of Nix's internal download buffer in bytes during `curl` transfers. If data is
not processed quickly enough to exceed the size of this buffer, downloads may stall.
The default is 1048576 (1 MiB).
