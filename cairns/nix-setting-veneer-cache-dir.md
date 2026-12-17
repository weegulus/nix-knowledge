+++
name = "nix-setting-veneer-cache-dir"
description = "nix.conf setting veneer-cache-dir -- *Linux only* Where `veneer-helper` keeps the metadata trees it writes."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-veneer-cache-dir"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: veneer-cache-dir

`veneer-cache-dir = ...` in nix.conf, `--veneer-cache-dir` / `--option veneer-cache-dir ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `"/run/nix/veneers"` |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (manix 2.37.0pre-5cc4538)

*Linux only*

Where [`veneer-helper`](#conf-veneer-helper) keeps the metadata trees
it writes. Nix mounts a tmpfs of its own there, sized by
[`veneer-cache-size`](#conf-veneer-cache-size), since a veneer holds an
inode for every path of its manifest.
