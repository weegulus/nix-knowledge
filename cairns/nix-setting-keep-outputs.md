+++
name = "nix-setting-keep-outputs"
description = "nix.conf setting keep-outputs -- If `true`, the garbage collector keeps the outputs of non-garbage derivations."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-keep-outputs", "gc-keep-outputs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: keep-outputs

`keep-outputs = ...` in nix.conf, `--keep-outputs` / `--option keep-outputs ...` on the command line.

aliases: `gc-keep-outputs`

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `false` |  |
| nix 2.36.0 | yes | `false` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | yes | `false` |  |
| lix 2.96.0 | yes | `false` |  |
| manix 2.37.0pre-5cc4538 | yes | `false` |  |
| nixdram 2.36.0-4 | yes | `false` |  |
| nixsuper 2.35.0pre-b327961 | yes | `false` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

If `true`, the garbage collector keeps the outputs of
non-garbage derivations. If `false` (default), outputs are
deleted unless they are GC roots themselves (or reachable from other
roots).

In general, outputs must be registered as roots separately. However,
even if the output of a derivation is registered as a root, the
collector still deletes store paths that are used only at build
time (e.g., the C compiler, or source tarballs downloaded from the
network). To prevent it from doing so, set this option to `true`.

This option only applies to garbage collection of the whole store
and does not affect deleting explicit paths.

## doc (lix 2.95.4, lix 2.96.0)

If `true`, the garbage collector will keep the outputs of
non-garbage derivations. If `false` (default), outputs will be
deleted unless they are GC roots themselves (or reachable from other
roots).

In general, outputs must be registered as roots separately. However,
even if the output of a derivation is registered as a root, the
collector will still delete store paths that are used only at build
time (e.g., the C compiler, or source tarballs downloaded from the
network). To prevent it from doing so, set this option to `true`.
