+++
name = "nix-setting-keep-derivations"
description = "nix.conf setting keep-derivations -- If `true` (default), the garbage collector keeps the derivations from which non-garbage store paths were built."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-keep-derivations", "gc-keep-derivations"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: keep-derivations

`keep-derivations = ...` in nix.conf, `--keep-derivations` / `--option keep-derivations ...` on the command line.

aliases: `gc-keep-derivations`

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

If `true` (default), the garbage collector keeps the derivations
from which non-garbage store paths were built. If `false`, they are
deleted unless explicitly registered as a root (or reachable from
other roots).

Keeping derivation around is useful for querying and traceability
(e.g., it allows you to ask with what dependencies or options a
store path was built), so by default this option is on. Turn it off
to save a bit of disk space (or a lot if `keep-outputs` is also
turned on).

This option only applies to garbage collection of the whole store
and does not affect deleting explicit paths.

## doc (lix 2.95.4, lix 2.96.0)

If `true` (default), the garbage collector will keep the derivations
from which non-garbage store paths were built. If `false`, they will
be deleted unless explicitly registered as a root (or reachable from
other roots).

Keeping derivation around is useful for querying and traceability
(e.g., it allows you to ask with what dependencies or options a
store path was built), so by default this option is on. Turn it off
to save a bit of disk space (or a lot if `keep-outputs` is also
turned on).
