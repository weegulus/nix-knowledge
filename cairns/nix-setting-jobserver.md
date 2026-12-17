+++
name = "nix-setting-jobserver"
description = "nix.conf setting jobserver -- If set to `true`, all local builds share one machine-wide pool of `jobserver-slots` build slots, across every client of the daemon."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-jobserver"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: jobserver

`jobserver = ...` in nix.conf, `--jobserver` / `--option jobserver ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `false` |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (nix 2.35.6+jobserver (live))

If set to `true`, all local builds share one machine-wide pool of [`jobserver-slots`](#conf-jobserver-slots) build slots, across every client of the daemon.

Every build holds one slot while it runs. A build that is parallel through [`cores`](#conf-cores) (its derivation sets `enableParallelBuilding`) also takes up to `cores - 1` more slots when it starts, if they are free.

A derivation that sets `enableJobserver = true` gets a private GNU make jobserver in its build directory, announced through `MAKEFLAGS`. Make then runs as many jobs as there are free slots, up to a fair share among the opted-in builds, and hands slots back as jobs finish. Such a derivation should not also pass a fixed `-j`, which makes GNU make ignore the jobserver; in Nixpkgs, leave `enableParallelBuilding` unset.

Slots are file locks under the Nix state directory, so a build that is killed, times out or crashes cannot leak them.
