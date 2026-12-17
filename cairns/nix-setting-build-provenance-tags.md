+++
name = "nix-setting-build-provenance-tags"
description = "nix.conf setting build-provenance-tags -- Arbitrary name/value pairs that are recorded in the build provenance of store paths built by this machine."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-build-provenance-tags"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: build-provenance-tags

`build-provenance-tags = ...` in nix.conf, `--build-provenance-tags` / `--option build-provenance-tags ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | yes | `{}` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (determinate 3.24.5-main.59ec5e4)

Arbitrary name/value pairs that are recorded in the build provenance of store paths built by this machine.
This can be used to tag builds with metadata such as the CI job URL, build cluster name, etc.
