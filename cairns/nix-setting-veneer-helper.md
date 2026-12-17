+++
name = "nix-setting-veneer-helper"
description = "nix.conf setting veneer-helper -- The program writing the metadata trees of the manifests a derivation lists in `__veneers`, run as `veneer-helper veneer build` and `veneer-helper veneer evict`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-veneer-helper"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: veneer-helper

`veneer-helper = ...` in nix.conf, `--veneer-helper` / `--option veneer-helper ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `null` |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (manix 2.37.0pre-5cc4538)

The program writing the metadata trees of the manifests a
derivation lists in [`__veneers`](https://nix.dev/manual/nix/latest/language/advanced-attributes.html#adv-attr-veneers),
run as `veneer-helper veneer build` and `veneer-helper veneer evict`.
Without it such a derivation fails to build.
