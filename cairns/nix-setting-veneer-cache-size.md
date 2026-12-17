+++
name = "nix-setting-veneer-cache-size"
description = "nix.conf setting veneer-cache-size -- *Linux only* How many bytes of kernel memory the veneers in `veneer-cache-dir` may take, about 1.1 KiB for each path."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-veneer-cache-size"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: veneer-cache-size

`veneer-cache-size = ...` in nix.conf, `--veneer-cache-size` / `--option veneer-cache-size ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `4294967296` |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (manix 2.37.0pre-5cc4538)

*Linux only*

How many bytes of kernel memory the veneers in
[`veneer-cache-dir`](#conf-veneer-cache-dir) may take, about 1.1 KiB
for each path. Writing a veneer evicts the least recently used ones
no build mounts until they fit, and the garbage collector evicts
the veneers of the manifests it deletes.
