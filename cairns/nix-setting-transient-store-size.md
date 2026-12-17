+++
name = "nix-setting-transient-store-size"
description = "nix.conf setting transient-store-size -- How many bytes of transient store paths, the outputs of derivations that set `__transient` and the paths those add while building, the store keeps."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-transient-store-size"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: transient-store-size

`transient-store-size = ...` in nix.conf, `--transient-store-size` / `--option transient-store-size ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `107374182400` |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (manix 2.37.0pre-5cc4538)

How many bytes of transient store paths, the outputs of
derivations that set `__transient` and the paths those add while
building, the store keeps. Builds check every
`min-free-check-interval` seconds, and the garbage collector before
its walk. Either evicts the least recently used ones that nothing
else refers to until they fit, and at most every ten minutes the
transient derivation files unused for ten minutes whatever the
size, since a build trace finds their outputs without them. A root
or a running build keeps a transient path, `keep-outputs` and
`keep-derivations` never do, and a transient path keeps every path
it refers to.
